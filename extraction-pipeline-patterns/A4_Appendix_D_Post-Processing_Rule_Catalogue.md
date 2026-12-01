# Appendix D: Post-Processing Rule Catalogue

Navigation: Previous: [[Appendix C: Command Reference]] | [[Home]] | Next: [[Appendix E: Lever Decision Rules]]

> AI reader note: this is the single list of the postprocess rule types that the service registers, with their parameters, what each does, an invented example, lane placement notes, traps and how many bundled profiles use it. Everything was read in `OCR_AWS/vision-document-ocr-service/app/pipeline/postprocess_engine.py` and in the bundled profiles on 2026-11-27, and every example was run against that engine (the outputs shown are the real ones; the data is invented). Counts change: re-count before you quote them (section 3 shows how). Parameter names and defaults are exactly as in the code; do not invent others. A rule can never repair a misread character: it works on the text the model already returned. Chapter 6 explains when to choose a rule; [[Appendix E: Lever Decision Rules]] says when a rule is the next lever. Never copy a real value into a rule: parameters copied from unconfirmed ground truth create the problem they measure (Case A).

---

## 1. How the engine behaves

| Behaviour | What the code does |
|---|---|
| Entry point | `run_postprocess_rules(fields, rules)` returns a new dictionary; the input is not changed |
| Order is semantics | Rules run strictly in list order. A later rule sees what an earlier rule produced |
| `type`, `fields`, `params` | A rule is `{type, fields, params}`. `fields` is a list of names; `null` means every key present. `params` depends on the type |
| Unknown type | Raises `ValueError("Unsupported postprocess rule type ...")`. A typo is loud |
| No new keys | A rule touches only keys that already exist in the dictionary. A named field that is absent is skipped, never created. Two types write a key on purpose: `era_date_convert` (its target field) and `fna_objectives` (its output field) |
| Rules that ignore `fields` | `era_date_convert` (uses `mappings`), `policy_backdating` (uses `policy_field` and `dob_field`) and `fna_objectives` (uses `options`). Setting `fields` on them does nothing |
| Non-string values | Most rules touch only `str` values and skip `None`, numbers, booleans and lists. Exceptions are listed per rule (`normalize_whitespace` and `presence_to_label` coerce) |
| Where it runs | Each lane runs the rules of its own bundle on its own raw values before the merge; the validator runs the rules of its bundle before the comparison (Chapter 3 and 6) |
| Config versus code | A rule entry is config (a push). A new rule type is code: a `_rule_<type>` function with the signature `(fields, rule) -> dict` plus one line in `_RULE_HANDLERS`, then tests, a build and a deployment |
| Tests | `tests/test_postprocess_engine.py` in the service repository |
| Database numbers | Config values loaded from the database can arrive as decimals; `era_date_convert` casts the base years to integers where it uses them, and any new rule needs the same care |

## 2. The registry at a glance

At the time of writing `_RULE_HANDLERS` holds 23 types. 21 are used by at least one of the 25 bundled profiles; `pin_by_pattern` and `set_constant` are used by none. 23 profiles carry rules (120 rule entries in total); 2 carry none. All 3 second-lane (Lane B) profiles carry at least one rule.

| # | Type | Family | Key parameters | Profiles using it | Rule entries |
|---|---|---|---|---|---|
| 1 | `strip_whitespace` | Whitespace | none | 3 | 3 |
| 2 | `normalize_whitespace` | Whitespace | none | 2 | 2 |
| 3 | `ideographic_spacing` | Whitespace | none | 3 | 4 |
| 4 | `strip_cjk_inner_spaces` | Whitespace | none | 1 | 2 |
| 5 | `strip_trailing_cjk_note` | Whitespace | none | 2 | 2 |
| 6 | `char_map` | Characters | `map` | 16 | 19 |
| 7 | `unicode_normalize` | Characters | `form` | 1 | 1 |
| 8 | `value_map` | Lookup | `map`, `case_insensitive` | 5 | 31 |
| 9 | `slash_split_value_map` | Lookup | `map`, `separator`, `join_with` | 2 | 2 |
| 10 | `null_if_in` | Lookup | `values`, `case_insensitive` | 2 | 4 |
| 11 | `code_normalize` | Lookup | `strip_chars_pattern`, `uppercase` | 2 | 2 |
| 12 | `regex_replace` | Pattern | `pattern`, `repl` | 6 | 27 |
| 13 | `pin_by_pattern` | Pattern | `pattern`, `canonical`, `branches` | none today | 0 |
| 14 | `era_date_convert` | Dates | `mappings`, `era_base_years`, `drop_source_fields` | 3 | 3 |
| 15 | `pad_slash_date` | Dates | `pattern` | 1 | 1 |
| 16 | `confusable_date_normalize` | Dates | none | 2 | 2 |
| 17 | `conditional_null` | Cross-field | `when_field`, `when_values_in` or `when_present`, `case_insensitive` | 4 | 6 |
| 18 | `presence_to_label` | Cross-field | `true_label`, `false_values` | 2 | 2 |
| 19 | `policy_backdating` | Cross-field | `policy_field`, `dob_field` | 2 | 2 |
| 20 | `fna_objectives` | Cross-field | `options`, `investment_suboptions`, `output_field` | 2 | 2 |
| 21 | `default_if_empty` | Defaults | `value` | 1 | 1 |
| 22 | `set_constant` | Defaults | `value` | none today | 0 |
| 23 | `hk_id_normalize` | ID repair | none | 2 | 2 |

Pairs that look related and are not the same: `value_map` and `slash_split_value_map` (the second one lower-cases tokens and has no `case_insensitive` switch); `pin_by_pattern` and `set_constant` (a pin fires only when a pattern matches, a constant always fires); `default_if_empty` and `set_constant` (the first fills only blanks); `pad_slash_date` and `regex_replace` (a static replacement string cannot zero-pad).

## 3. How to count (and re-count) usage

Read the registry: count the keys of `_RULE_HANDLERS` in `postprocess_engine.py`. Count usage: for each file in `app/pipeline/resources/bundled_profiles/`, read the top-level key `postprocess_rules` (a list of `{type, fields, params}`; it can be empty) and count `type` values per file and in total. A rule entry with only a `type` (no `fields`, no `params`) is valid. Do not search the files for the type name as text: a description can contain the word.

```python
import json, glob, collections
usage = collections.defaultdict(set); entries = collections.Counter()
for path in sorted(glob.glob("app/pipeline/resources/bundled_profiles/*.json")):
    for rule in json.load(open(path)).get("postprocess_rules") or []:
        usage[rule["type"]].add(path); entries[rule["type"]] += 1
for rule_type in sorted(usage):
    print(rule_type, len(usage[rule_type]), entries[rule_type])
```

Run it from the service repository root. It only reads files. Types missing from its output are the ones no bundled profile uses today.

## 4. The catalogue

Notation: `U+3000` is the ideographic (full-width) space. Examples show a rule and the effect on invented data; `->` means "becomes". Every output below was produced by the real engine.

### Whitespace and spacing

#### 1. `strip_whitespace`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Strips leading and trailing whitespace from string values. Touches no other value |
| Invented example | `{"type": "strip_whitespace", "fields": ["name"]}`: "  Ab Cd \n" -> "Ab Cd"; a number in another field is untouched |
| Lane placement | Put it in the lane that produces the padded value, and in the validator's bundle (the same bundle) so the comparison sees the same text |
| Traps | It does not touch inner whitespace, including an ideographic space inside a value (an ideographic space at either end is stripped, because Python counts it as whitespace; tested). Numbers, booleans and lists are skipped |
| Bundled profiles | 3 profiles, 3 entries |

#### 2. `normalize_whitespace`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Coerces every non-null value to a string, replaces U+3000 with a space, collapses every whitespace run to one space and strips |
| Invented example | `{"type": "normalize_whitespace", "fields": ["note", "count"]}`: note "a" + U+3000 + " b" + tab + " c" -> "a b c"; count 5 -> "5" |
| Lane placement | Per lane, as for any rule. Use `fields` to list the text fields |
| Traps | With `fields` null it hits every key: a boolean `true` becomes the string "True" and a list `["x", "y"]` becomes the string "['x', 'y']". It also removes the ideographic space that `ideographic_spacing` writes, so it must not run after it on the same field |
| Bundled profiles | 2 profiles, 2 entries (both without `fields`, so every key is touched) |

#### 3. `ideographic_spacing`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Splits a string on ASCII spaces; if there is more than one token, joins them with U+3000. A single token is left unchanged |
| Invented example | `{"type": "ideographic_spacing", "fields": ["nm"]}`: "ab cd" -> "ab" + U+3000 + "cd" |
| Lane placement | If Lane B owns a name field and Lane A's profile joins name parts with U+3000, Lane B's profile needs the same rule, or the values arrive in a different format (Chapter 6) |
| Traps | Only ASCII spaces are split: a tab or a value that already holds U+3000 is not normalised. Repeated spaces collapse to one separator. It fires on every multi-token value of the field, including free text |
| Bundled profiles | 3 profiles, 4 entries (one of them a second-lane profile) |

#### 4. `strip_cjk_inner_spaces`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Removes whitespace that sits between two CJK or full-width characters (ranges U+3000 to U+9FFF and U+FF00 to U+FFEF). The ideographic space itself is whitespace and is removed too |
| Invented example | `{"type": "strip_cjk_inner_spaces", "fields": ["nm"]}`: two ideographs separated by a space -> the two ideographs joined |
| Lane placement | Per lane and validator, like every rule |
| Traps | It removes the separator that `ideographic_spacing` creates between two CJK name parts: the two rules do opposite things, so never put both on the same field. A space between a Latin letter and a CJK character is kept |
| Bundled profiles | 1 profile, 2 entries |

#### 5. `strip_trailing_cjk_note`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Removes whitespace followed by a block of CJK or full-width characters at the end of a string (U+4E00 to U+9FFF, U+3000 to U+303F, U+FF00 to U+FFEF), then strips |
| Invented example | `{"type": "strip_trailing_cjk_note", "fields": ["place"]}`: "Tokyo " + two ideographs -> "Tokyo" |
| Lane placement | Per lane and validator |
| Traps | It cannot tell an annotation from data: a legitimate value that ends with a space and ideographs loses them (a given name written in ideographs after a space would be cut). Hiragana and katakana are outside its ranges, so a trailing kana note stays. Apply it only to fields where a trailing CJK block is known to be a note |
| Bundled profiles | 2 profiles, 2 entries (both without `fields`) |

### Characters and width

#### 6. `char_map`

| Item | Entry |
|---|---|
| Parameters | `map`: single character to replacement string |
| What it does | Replaces individual characters 1:1 in string values. A single compiled pattern is applied, so replacements are not chained |
| Invented example | `{"type": "char_map", "fields": ["nm"], "params": {"map": {"（": "(", "）": ")"}}}`: "（ab）" -> "(ab)". The reverse map restores full-width brackets (Case X) |
| Lane placement | The most common rule: 16 profiles. A model swap in the primary lane can create a new separator in list fields; a per-field `char_map` in that lane's bundle removes it (Case T). The second lane needs its own copy |
| Traps | Keys must be single characters: a key with two characters puts both characters in the match set and the lookup then fails with a `KeyError` at run time (tested: key "ab", value "a" raised an error). An empty `map` returns the fields unchanged. It does not fold width in general: that is `unicode_normalize` |
| Bundled profiles | 16 profiles, 19 entries (including 1 second-lane profile) |

#### 7. `unicode_normalize`

| Item | Entry |
|---|---|
| Parameters | `form` (default "NFKC") |
| What it does | Applies Python's `unicodedata.normalize` to string values |
| Invented example | `{"type": "unicode_normalize", "fields": ["a", "b"]}`: full-width "ABC12" -> "ABC12"; half-width "ｶ" + voiced mark -> the single full-width katakana |
| Lane placement | Same as other rules; put it before value maps and lookups so they see one width |
| Traps | NFKC changes more than width: full-width brackets become ASCII brackets and compatibility characters are rewritten. If a later `char_map` restores full-width characters, order the two deliberately. It is the opposite of what a consumer wants if the consumer needs full-width output |
| Bundled profiles | 1 profile, 1 entry |

### Lookups

#### 8. `value_map`

| Item | Entry |
|---|---|
| Parameters | `map`: string to value (the value may be any JSON type); `case_insensitive` (default true) |
| What it does | Exact-match substitution: tries the stripped value as is, then (if case-insensitive) its lower-cased form. No match leaves the value unchanged |
| Invented example | `{"type": "value_map", "fields": ["ans"], "params": {"map": {"yes": "Y", "no": "N"}}}`: "Yes" -> "Y"; "maybe" unchanged |
| Lane placement | Put one per field group; the validator runs the same map, so both readings land on the same label |
| Traps | The lower-cased lookup finds only lower-case keys: with the map `{"Yes": "Y"}` the value "yes" is not mapped (tested: stays "yes"). Matching is on the whole value, so "Yes, signed" is not matched. A mapped value is not re-checked by a later map unless that map is placed after it. The map is the cheapest place to copy a ground-truth wording that has a typo |
| Bundled profiles | 5 profiles, 31 entries (the most entries of any type) |

#### 9. `slash_split_value_map`

| Item | Entry |
|---|---|
| Parameters | `map`: lower-case token to replacement; `separator` (default "/"); `join_with` (default " / ") |
| What it does | Splits a string on the separator, strips each token, maps each token through `map` using the lower-cased token (an unmapped token stays as it is), and rejoins with `join_with` into one string |
| Invented example | `{"type": "slash_split_value_map", "fields": ["doc"], "params": {"map": {"passport": "PP", "id card": "ID"}}}`: "Passport/ID Card" -> "PP / ID" |
| Lane placement | Per lane and validator |
| Traps | This is the only splitting rule and its output is a string, not a list. There is no general comma-split rule and no rule that produces a list. A list shape comes from the API (the `response_list_fields` key of the feature config shapes listed fields into a list at the result endpoint), and inside the pipeline everything stays text (Case F). There is no `case_insensitive` switch: the token is always lower-cased, so map keys must be lower case (tested: key "Passport" does not match, and the value comes back as "Passport / ID Card" with only the separator changed). Rejoining changes "a/b" into "a / b" |
| Bundled profiles | 2 profiles, 2 entries (both use the default separator) |

#### 10. `null_if_in`

| Item | Entry |
|---|---|
| Parameters | `values`: list of strings; `case_insensitive` (default true) |
| What it does | Sets a string value to `None` when its stripped (and lower-cased) form is in the set |
| Invented example | `{"type": "null_if_in", "fields": ["a"], "params": {"values": ["n/a", "-"]}}`: "N/A " -> null |
| Lane placement | Per lane and validator. For an override field, a null in Lane B replaces a Lane A value (Chapter 3) |
| Traps | Whole-value match only. Turning a filler into null changes blank statistics: a blank false positive can become a correct blank, or the reverse if the ground truth keeps the filler |
| Bundled profiles | 2 profiles, 4 entries |

#### 11. `code_normalize`

| Item | Entry |
|---|---|
| Parameters | `strip_chars_pattern` (default whitespace and hyphen: `[\s-]+`); `uppercase` (default true) |
| What it does | Removes the matched characters and upper-cases the result |
| Invented example | `{"type": "code_normalize", "fields": ["c"]}`: "ab-12 34" -> "AB1234". With `uppercase` false and pattern `\s+`: "ab-12 34" -> "ab-1234" |
| Lane placement | Per lane and validator |
| Traps | It removes hyphens by default: a code that must keep its hyphen is damaged. It upper-cases by default: a code that is case-sensitive is damaged |
| Bundled profiles | 2 profiles, 2 entries |

### Patterns

#### 12. `regex_replace`

| Item | Entry |
|---|---|
| Parameters | `pattern` (required); `repl` (default empty string; may use backreferences) |
| What it does | Applies `re.sub(pattern, repl, value)` to string values |
| Invented example | pattern `^(\d{1,2})[/\-\s]+(\d{1,2})[/\-\s]+(\d{2,4})$`, repl `\1/\2/\3`: "12 - 3 - 2025" -> "12/3/2025" |
| Lane placement | Per lane and validator. It is the workhorse: 27 entries in 6 profiles |
| Traps | `pattern` is required: a missing key raises a `KeyError`. With `fields` null the pattern hits every string key. There is no flags parameter: use inline flags in the pattern. In JSON, backslashes are doubled (`\\1`). A static replacement cannot zero-pad (use `pad_slash_date`). The pattern is not anchored unless you anchor it: it can rewrite part of a longer value |
| Bundled profiles | 6 profiles, 27 entries |

#### 13. `pin_by_pattern`

| Item | Entry |
|---|---|
| Parameters | `pattern` (required regex, searched); `canonical`; `branches`: list of `{contains, value}` tried in order |
| What it does | If the regex is found in a non-empty string, sets the value to the first branch whose `contains` text is in the value; if none matches, to `canonical` (when given) |
| Invented example | pattern `^Form`, canonical "Form A", one branch `{"contains": "(2)", "value": "Form A2"}`: "Form A (2)" -> "Form A2"; "Form x" -> "Form A"; "Other" unchanged |
| Lane placement | A pin must exist in every lane and in the validator's bundle, or the readings disagree. Since the validator runs the bundle's rules, today both readers receive the same pin and agree on the pinned value |
| Traps | A pin copied from ground truth that has a typo writes the wrong title on every document (Case A). Before the validator ran the bundle's rules this made every document LOW; today both readers would agree on the wrong title and the cell would be HIGH and wrong. It replaces what the model read, so it hides a genuine variant. With neither a matching branch nor `canonical` the value is unchanged |
| Bundled profiles | none today |

### Dates

#### 14. `era_date_convert`

| Item | Entry |
|---|---|
| Parameters | `mappings`: list of `{raw_field, target_field}`; `era_base_years`: era marker to base year (Gregorian year = base + N, and base + 1 for "year one"); `drop_source_fields` (default true) |
| What it does | Reads era text that the model returned verbatim in the raw field (full era name, single-letter abbreviation or short kanji, followed by year, month and day in kanji), converts it to an ISO date and writes it into the target field. A plain four-digit year date is also accepted. If parsing fails, the target keeps whatever the model already put there |
| Invented example | `era_base_years` `{"R": 2018, "H": 1988}`: raw "R7" + year-month-day markers for 3 / 5 -> target "2025-03-05"; raw for "H" + "year one" 4 / 1 -> "1989-04-01" |
| Lane placement | The extractor is asked for the verbatim era text in the raw field because model arithmetic is unreliable; the rule removes the arithmetic from the critical path. The second lane that reads the raw date needs the rule too |
| Traps | It always removes the raw field when `drop_source_fields` is true, even when parsing failed (tested: the raw field was gone and the target kept its old value). It cannot repair a lost era marker: a handwritten letter read as a digit leaves nothing to parse (Case L). It checks the day only as 1 to 31, so "February 31" becomes "2025-02-31". It ignores `fields`. It writes a key that may not have existed |
| Bundled profiles | 3 profiles, 3 entries |

#### 15. `pad_slash_date`

| Item | Entry |
|---|---|
| Parameters | `pattern` (default `(\d{4})/(\d{1,2})/(\d{1,2})`; must keep three groups in year, month, day order) |
| What it does | Rewrites a slash date to zero-padded ISO text |
| Invented example | "2025/2/7" -> "2025-02-07" |
| Lane placement | Per lane and validator |
| Traps | There is no validity check: "2025/13/45 10:30" -> "2025-13-45 10:30". The pattern is searched, not anchored, so a date inside a longer string is rewritten in place |
| Bundled profiles | 1 profile, 1 entry |

#### 16. `confusable_date_normalize`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | For a day-first slash date (`d/m/yyyy`), tries single-digit replacements from a fixed look-alike table and accepts a candidate only if it is a valid date in a plausible year range (1900 to next year). An already valid, plausible date is never changed |
| Invented example | "30/02/1990" (no such day) -> "30/07/1990"; "31/12/1990" unchanged |
| Lane placement | Per lane and validator |
| Traps | It guesses: the repaired date is plausible, not known. The year range uses today's date, so the same input can behave differently in a later year. Only slash-separated day-first dates with a four-digit year are considered. It is product-specific (it replaced a former per-form function) |
| Bundled profiles | 2 profiles, 2 entries |

### Cross-field

#### 17. `conditional_null`

| Item | Entry |
|---|---|
| Parameters | `when_field` (required); either `when_values_in` (list) or `when_present` (true or false); `case_insensitive` (default true, only for `when_values_in`) |
| What it does | Sets the target fields to `None` when the trigger field matches: `when_present` true means "has a non-empty string"; false means "is missing, empty or not a string"; `when_values_in` means the stripped (lower-cased) value is in the list |
| Invented example | `{"type": "conditional_null", "fields": ["old_a", "old_b"], "params": {"when_field": "new_tel", "when_present": true}}`: with `new_tel` "555", `old_a` and `old_b` -> null. Another entry: when `relation` is "self", null `sig` |
| Lane placement | The trigger must be in the same dictionary as the target, so the rule belongs where both fields are read. A Lane A rule cannot see a Lane B value that replaces its trigger later |
| Traps | It reads the current value of the trigger: a `char_map` or `value_map` that runs after it changes what it would have seen. With `when_present` false it nulls the targets when the trigger key is absent altogether (tested), so a field that is not extracted by that lane triggers it. Only string triggers count as "present". When `when_present` is set, `when_values_in` is ignored. This is how Case AI computed layout exclusivity |
| Bundled profiles | 4 profiles, 6 entries |

#### 18. `presence_to_label`

| Item | Entry |
|---|---|
| Parameters | `true_label` (default "Signed"); `false_values` (default `["false", "no", "n", ""]`, matched case-insensitively) |
| What it does | A string in the false set becomes `None`; any other non-empty string becomes the label; an empty string becomes `None`; any non-string value becomes `None` |
| Invented example | "Yes" -> "Signed"; "no" -> null; "" -> null; the boolean `true` -> null |
| Lane placement | Per lane and validator. Put it after anything that normalises ticks |
| Traps | A real boolean `true` becomes null, because only strings are inspected (tested). A cell that the model fills with an explanatory sentence becomes "Signed". It is deliberately lossy: it throws away what the model read |
| Bundled profiles | 2 profiles, 2 entries |

#### 19. `policy_backdating`

| Item | Entry |
|---|---|
| Parameters | `policy_field` (default `policyBackdating`); `dob_field` (default `applicantDateOfBirth`) |
| What it does | When the policy field holds a tick-like word (true, yes, y, 1, checked, selected, ticked), writes "Y," plus the day before the applicant's birthday in the current year as `dd/mm/yyyy`; or just "Y" when the date of birth cannot be read. An explicit date or a clearly negative word leaves the field as it is |
| Invented example | field "Yes", date of birth "15/06/1990" -> "Y,14/06/" + the current year; date of birth empty -> "Y"; field already "12/05/2025" -> unchanged |
| Lane placement | Both fields must be in the same dictionary. It ignores `fields` |
| Traps | The output depends on the calendar year in which it runs, so the same input gives a different output next year, and a local run in a different year than a baseline is not comparable. The default field names are product-specific. It is a derivation, not a read: ground truth and the rule must agree on the convention |
| Bundled profiles | 2 profiles, 2 entries |

#### 20. `fna_objectives`

| Item | Entry |
|---|---|
| Parameters | `options`: list of `{field, label}`; `investment_suboptions`: list of `{field, label}`; `output_field` (default `objectivesForSeekingInsurance`) |
| What it does | Builds one string from tick-box fields: each ticked option's label, joined with "; ". When the ticked option's field is named `investment`, ticked sub-options are appended in brackets |
| Invented example | options saving and investment, one sub-option "Funds": ticks on all three -> "Saving; Investment [Funds]"; nothing ticked -> null |
| Lane placement | Reads the checkbox fields of its own dictionary. It ignores `fields` |
| Traps | It always writes the output key, even when no option field exists in the dictionary (the output is then null). The field name `investment` is hard-coded. A tick is a recognised word or a check mark: other marks are not ticks. It is product-specific |
| Bundled profiles | 2 profiles, 2 entries |

### Defaults and constants

#### 21. `default_if_empty`

| Item | Entry |
|---|---|
| Parameters | `value`: the literal to assign |
| What it does | Replaces `None` or a whitespace-only string in a target field with the literal; non-empty values are untouched |
| Invented example | `{"type": "default_if_empty", "fields": ["flag"], "params": {"value": "No"}}`: null -> "No"; "  " -> "No"; "Yes" unchanged. If `flag` is absent from the dictionary it stays absent |
| Lane placement | Think about the lane first. If it sits in Lane B's profile on an override field, Lane B's null becomes the default before the merge, and the default then replaces Lane A's real value (this follows from the merge order in the code; it was not tested here). Put it in the lane that owns the final value, or in a profile with no override |
| Traps | Fills blanks: if the ground truth keeps those cells blank, every filled blank is a false positive (Case M required a business agreement). Because it does not create absent keys, a model that omits the key keeps the key missing. A new default is a decision for the owner |
| Bundled profiles | 1 profile, 1 entry |

#### 22. `set_constant`

| Item | Entry |
|---|---|
| Parameters | `value`: the literal |
| What it does | Overwrites every target field with the literal, regardless of its current value, provided the key exists |
| Invented example | `{"type": "set_constant", "fields": ["docType"], "params": {"value": "FORM-A"}}`: "Forn A" -> "FORM-A"; the named absent key is not created |
| Lane placement | Constants belong in the rule list, not in the prompt (Chapter 5). Put it in every bundle that returns the field |
| Traps | It destroys information: a wrong constant copied from ground truth is applied to every document. A constant that reaches the validator through the same bundle is agreed by both readers, so a wrong constant is HIGH and wrong |
| Bundled profiles | none today |

### ID repair

#### 23. `hk_id_normalize`

| Item | Entry |
|---|---|
| Parameters | none |
| What it does | Keeps the leading one or two letters and replaces look-alike letters in the rest with digits (O or o to 0, I or l to 1, Z z Y y to 2, S to 5, B to 8, G to 6). The repaired value is used only if it matches an ID pattern (one or two letters, six or seven digits, optional bracketed digit or A) |
| Invented example | "XY12O456" -> "XY120456"; "XY12O45" (five digits after repair) -> unchanged |
| Lane placement | Per lane and validator |
| Traps | It can only change a value into a valid-looking one: it cannot tell which digit was misread, so it can make a wrong value look right and HIGH. The letter table is fixed. It is product-specific |
| Bundled profiles | 2 profiles, 2 entries |

## 5. Lane placement notes

| Situation | What to do |
|---|---|
| A rule fixes a format of a value that Lane B overrides | Add the same rule to the second profile; Lane A's rule does not run on Lane B's value |
| The primary reading and the validator reading differ in format only | Both run the rules of their own bundle, so check that the rule exists in the bundle the validator uses; the primary and validator format then agree |
| A rule reads a trigger field | Keep trigger and target in one lane; the merge happens after the rules |
| A rule that fills or nulls an override field in Lane B | Remember the merge: Lane B's value, null included, replaces Lane A's value unless the crop failed |
| A rule that is only needed in one layout variant | Make it conditional on a field that exists only in that variant (`conditional_null`), not on a hint |
| A rule that uses today's date | Mark the run date in the notes (`confusable_date_normalize`, `policy_backdating`) |

## 6. Common ordering patterns

| Pattern | Why |
|---|---|
| Spacing and width first, then lookups | Maps and regexes then see one form of the text |
| `unicode_normalize` before `char_map` that restores full-width | The restoring map must be last |
| `value_map` after any case or width change | The map key must match the text it sees |
| Cross-field rules after the rules that finalise their trigger | The trigger value is read at that moment |
| Date conversion before any rule that reads the date | The target field is only written when parsing works |
| Defaults last | A default must see the final null or blank |

## 7. Repository rule versus demo choice

| Item | Repository (verified) | Lever simulator demo |
|---|---|---|
| Types registered | 23 | Implements 17 of them with the same semantics (order, `fields` null, no new keys, unknown type raises) |
| Not in the demo | | `strip_cjk_inner_spaces`, `strip_trailing_cjk_note`, `confusable_date_normalize`, `policy_backdating`, `hk_id_normalize`, `fna_objectives` |
| Rules before the merge | Each lane and the validator run their own bundle's rules | The same |
| Gate numbers for a rule experiment | Those in [[Appendix E: Lever Decision Rules]] | Demo floors and allowances are demo choices, not repository thresholds |
| Effect sizes | Measured on real forms in the cases of Chapter 8 | **SIMULATION: effect sizes are invented** |

## 8. Adding a new rule type

1. Prefer a generic type over a form-specific hack; for a derivation across fields (for example "earliest of two dates") design a generic type with a per-form switch, default off.
2. Write `_rule_<type>(fields, rule) -> dict` that returns a new dictionary and does not mutate the input; resolve targets with the same helper as the others so that no new keys appear unless that is the point.
3. Register it in `_RULE_HANDLERS`; add unit tests next to the existing engine tests.
4. Remember that it is code: pull request, build, deployment order, then the config that uses it.
5. Run the whole set, list every changed cell, check blank-expected documents, and record it with the rule change record of [[Appendix A: Templates]].

---

Related: [[6. Post-Processing Rules: The Deterministic Lever]] | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix E: Lever Decision Rules]] | [[Appendix G: Common Mistakes]]

Back to [[Home]]
