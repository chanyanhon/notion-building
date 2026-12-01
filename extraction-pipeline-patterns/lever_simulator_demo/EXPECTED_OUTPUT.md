# Expected output

Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below and writes this file). All commands run from the `lever_simulator_demo/` folder. Seeds are fixed and nothing depends on the date, so the output is the same on any day. All data is synthetic. **SIMULATION: effect sizes are invented.** A non-zero exit code is part of the lesson (1 FAIL, 3 INCONCLUSIVE) and is shown under each block.

## 1. The world

Forty invented documents, three layouts, eight scored fields. Layout B prints the table field higher than the crops assume; layout C has no table and no witness row. Every error rate is invented.

```
$ python3 -B tools/run_demo.py world
WORLD: synthetic documents, layouts and noisy readers
SIMULATION: effect sizes are invented
40 documents (data seed 7): layout A 22, layout B 12, layout C 6; 8 scored fields plus the meta field formTitle (used by trap 3 only).
Reported document: D005 (layout A, flagged hard for witnessName: the reader misses it most of the time).
Readers: Lane A = whole page (also the validator); Lane B = crops. Every cell draws from its own stream seeded by (noise seed, document, lane, field), so runs are reproducible and a rate change moves a cell only where it crosses its draw.

Fields and invented reader profiles  (fmt = right characters in the reader's own wrong format, a rule can fix it; wrong = misread, a rule cannot; empty = nothing read)
field          kind                                     printed on  Lane A fmt/wrong/empty  Lane B fmt/wrong/empty
-------------  ---------------------------------------  ----------  ----------------------  ----------------------
holderName     name with an ideographic space           A B C       0.60 / 0.03 / 0.01      0.60 / 0.02 / 0.01
birthDate      date printed with an era (ISO expected)  A B C       0.30 / 0.06 / 0.01      0.30 / 0.04 / 0.01
tickMark       checkbox (Yes / No)                      A B C       0.50 / 0.00 / 0.25      0.50 / 0.00 / 0.03
amount         amount, digits only expected             A B C       0.55 / 0.05 / 0.01      0.55 / 0.03 / 0.01
diagnoses      list field ('a / b / c' expected)        A B C       0.55 / 0.05 / 0.02      0.55 / 0.03 / 0.01
witnessName    handwriting-like, noisy                  A B         0.20 / 0.35 / 0.03      0.20 / 0.15 / 0.02
admissionDays  table region on layouts A and B only     A B         0.30 / 0.06 / 0.02      0.30 / 0.03 / 0.01
remarks        blank expected on most documents         A B C       0.00 / 0.05 / 0.05      0.00 / 0.03 / 0.03

Row position of the crop-able fields (fraction of page height); the crops are calibrated on layout A
field          layout A   layout B   layout C
-------------  ---------  ---------  ---------
tickMark       0.28-0.32  0.28-0.32  0.28-0.32
admissionDays  0.58-0.66  0.44-0.52  absent
witnessName    0.78-0.84  0.78-0.84  absent

Default Lane B crops (top-bottom, DPI 300): tickCrop 0.26-0.34 -> tickMark; tableCrop 0.55-0.70 -> admissionDays; signCrop 0.76-0.86 -> witnessName
A crop taller than 0.28 of the page includes neighbouring rows (+0.15 misread chance); a row only partly inside the crop is read clipped (wrong, not empty); a row fully outside is read empty.

First 6 documents (truth values; <IS> is the ideographic space U+3000, <null> is blank)
doc   lay  holderName      birthDate   tickMark  amount  diagnoses                          witnessName  admissionDays  remarks
----  ---  --------------  ----------  --------  ------  ---------------------------------  -----------  -------------  ------------------
D001  A    Maeda<IS>Kaito  1966-11-17  No        45400   arthritis / migraine               Endo Ren     13             <null>
D002  A    Jinno<IS>Taro   1967-06-01  No        64900   hypertension / arthritis           Jinno Mina   20             referred to clinic
D003  C    Maeda<IS>Yui    2000-02-17  Yes       15700   diabetes / anemia / migraine       <null>       <null>         <null>
D004  B    Baba<IS>Riko    1954-01-20  No        45700   migraine / arthritis               Maeda Kaito  12             <null>
D005  A    Hara<IS>Haru    2015-11-21  No        50300   arthritis / hypertension / anemia  Daito Haru   13             <null>
D006  B    Baba<IS>Kaito   2014-06-27  No        36000   arthritis                          Aoki Riko    4              <null>
```

Exit code: 0

## 2. The levers

Six levers ordered by cost, blast radius and undo. A scenario is a chain of levers.

```
$ python3 -B tools/run_demo.py levers
LEVERS: six levers, cheapest first; a scenario is a chain of levers
SIMULATION: effect sizes are invented
#  lever              function                                 lives in
-  -----------------  ---------------------------------------  --------------------------------------------------------------------------------------
1  Hint or prompt     add_hint                                 profile `hints` / whole-page user prompt
2  Postprocess rule   add_rules                                profile `postprocess_rules` (per lane)
3  Crop, margin, DPI  set_margin / move_edge / set_dpi_lane_a  profile `layout` (custom regions)
4  Second lane        enable_second_lane                       feature config `secondary_profile_id` + `secondary_override_fields` + a second profile
5  Model or effort    set_model                                feature config or profile `runtime`
6  Code               set_merge_mode                           service code (merge, rule engine, response shape)

#  blast radius                                                                undo
-  --------------------------------------------------------------------------  -------------------
1  whole-page prompt: every field of that call; crop hint: that crop's fields  config push
2  only the named fields, in the lane that holds the rule                      config push
3  the fields of that region                                                   config push
4  only the override fields                                                    remove two keys
5  every field of the lane                                                     config push
6  every form that uses the code path                                          revert and redeploy

#  cost
-  ---------------------------------------------------------------------------------------------------
1  minutes to write; needs repeats to judge; contagion risk on a shared prompt
2  no model call, no variance; cannot repair a misread
3  latency grows with crop height; too tall adds distractors; DPI does nothing on a whole-page profile
4  one more call per crop (concurrent); needs its own rules; its null replaces Lane A
5  owner approval, full-set run, slower calls
6  PR, tests, deployment, then config

Named scenarios
scenario               what it does
---------------------  -----------------------------------------------------------------------------------------------------
baseline               Whole-page Lane A, no rules, no second lane. The reference.
shipping_rules         Baseline plus the Lane A rule set.
hint_shared_a          A general hint on the shared whole-page prompt for witnessName (wording shared-1).
hint_shared_b          A general hint on the shared whole-page prompt for witnessName (wording shared-4).
hint_overfit           A hint that uses the reported document's own characters (trap 1).
rules_wrong_order      Same rules, but ideographic spacing runs BEFORE whitespace normalisation: order is semantics.
rules_default_remarks  Shipping rules plus a default for the blank-expected field remarks.
dpi_lane_a             Whole-page DPI raised to 300: not wired, expect no change.
second_lane            Second lane with three crops calibrated on layout A, and NO rules in the Lane B profile.
second_lane_rules      Second lane with its own rules. Crops are calibrated on layout A only.
second_lane_failures   Like second_lane_rules, but 15 percent of the crop calls fail (invented rate).
second_lane_legacy     second_lane_failures under the older non-null-only merge.
crop_margin            second_lane_rules with a uniform crop margin of 0.11: reaches layout B, adds distractors and latency.
crop_edge              second_lane_rules with ONE edge moved: the table crop starts at 0.42.
strong_model           Shipping rules and the stronger model on every field.
pin_gt_typo            A pin copied from a ground truth that has a typo on every row (trap 3).
```

Exit code: 0

## 3. A scenario in detail

One config: its rules per lane, crops, margin and simulated latency.

```
$ python3 -B tools/run_demo.py levers --scenario crop_edge
LEVERS: six levers, cheapest first; a scenario is a chain of levers
SIMULATION: effect sizes are invented
#  lever              function                                 lives in
-  -----------------  ---------------------------------------  --------------------------------------------------------------------------------------
1  Hint or prompt     add_hint                                 profile `hints` / whole-page user prompt
2  Postprocess rule   add_rules                                profile `postprocess_rules` (per lane)
3  Crop, margin, DPI  set_margin / move_edge / set_dpi_lane_a  profile `layout` (custom regions)
4  Second lane        enable_second_lane                       feature config `secondary_profile_id` + `secondary_override_fields` + a second profile
5  Model or effort    set_model                                feature config or profile `runtime`
6  Code               set_merge_mode                           service code (merge, rule engine, response shape)

#  blast radius                                                                undo
-  --------------------------------------------------------------------------  -------------------
1  whole-page prompt: every field of that call; crop hint: that crop's fields  config push
2  only the named fields, in the lane that holds the rule                      config push
3  the fields of that region                                                   config push
4  only the override fields                                                    remove two keys
5  every field of the lane                                                     config push
6  every form that uses the code path                                          revert and redeploy

#  cost
-  ---------------------------------------------------------------------------------------------------
1  minutes to write; needs repeats to judge; contagion risk on a shared prompt
2  no model call, no variance; cannot repair a misread
3  latency grows with crop height; too tall adds distractors; DPI does nothing on a whole-page profile
4  one more call per crop (concurrent); needs its own rules; its null replaces Lane A
5  owner approval, full-set run, slower calls
6  PR, tests, deployment, then config

Named scenarios
scenario               what it does
---------------------  -----------------------------------------------------------------------------------------------------
baseline               Whole-page Lane A, no rules, no second lane. The reference.
shipping_rules         Baseline plus the Lane A rule set.
hint_shared_a          A general hint on the shared whole-page prompt for witnessName (wording shared-1).
hint_shared_b          A general hint on the shared whole-page prompt for witnessName (wording shared-4).
hint_overfit           A hint that uses the reported document's own characters (trap 1).
rules_wrong_order      Same rules, but ideographic spacing runs BEFORE whitespace normalisation: order is semantics.
rules_default_remarks  Shipping rules plus a default for the blank-expected field remarks.
dpi_lane_a             Whole-page DPI raised to 300: not wired, expect no change.
second_lane            Second lane with three crops calibrated on layout A, and NO rules in the Lane B profile.
second_lane_rules      Second lane with its own rules. Crops are calibrated on layout A only.
second_lane_failures   Like second_lane_rules, but 15 percent of the crop calls fail (invented rate).
second_lane_legacy     second_lane_failures under the older non-null-only merge.
crop_margin            second_lane_rules with a uniform crop margin of 0.11: reaches layout B, adds distractors and latency.
crop_edge              second_lane_rules with ONE edge moved: the table crop starts at 0.42.
strong_model           Shipping rules and the stronger model on every field.
pin_gt_typo            A pin copied from a ground truth that has a typo on every row (trap 3).

Scenario crop_edge: second_lane_rules with ONE edge moved: the table crop starts at 0.42.
  hints          : none
  Lane A rules   : 11 (conditional_null, default_if_empty, era_date_convert, ideographic_spacing, normalize_whitespace, null_if_in, regex_replace, slash_split_value_map, unicode_normalize, value_map)
  Lane B rules   : 4 (default_if_empty, normalize_whitespace, regex_replace, value_map)
  second lane    : yes; crops: tickCrop 0.26-0.34, tableCrop 0.42-0.70, signCrop 0.76-0.86; margin 0.00; override fields: tickMark, admissionDays, witnessName
  model          : standard; Lane A DPI 200 (not wired for a whole-page profile: no effect)
  code switches  : merge mode current; validator rules bundle; crop failure rate 0.0
  simulated wall : 12.0 s per document (Lane A 12.0 s, Lane B 4.7 s, 3 crop calls)
```

Exit code: 0

## 4. The rule engine

Seventeen real rule types, worked examples, order is semantics, a typo is loud.

```
$ python3 -B tools/run_demo.py rules
RULES: a small engine that mirrors the service's rule registry (17 of the 23 registered types)
SIMULATION: effect sizes are invented
Rules run strictly in list order; `fields` null means every key present; a rule never adds a key (the era rule writes its target on purpose); an unknown type raises an error. Each lane and the validator run the rules of their OWN bundle.
Not implemented here (product-line specific or date dependent): strip_cjk_inner_spaces, strip_trailing_cjk_note, confusable_date_normalize, policy_backdating, hk_id_normalize, fna_objectives.
At the time of writing no bundled profile of the service uses pin_by_pattern or set_constant (checked by searching the profile JSON).

Implemented types and parameters
type                   params                                             what it does
---------------------  -------------------------------------------------  ----------------------------------------------------------------------
strip_whitespace       (none)                                             strip both ends of string values
normalize_whitespace   (none)                                             coerce to str, U+3000 and any whitespace run become one space, strip
char_map               map                                                replace single characters 1:1 (e.g. full-width brackets)
ideographic_spacing    (none)                                             join space-separated tokens with U+3000 (one token: unchanged)
value_map              map, case_insensitive=true                         exact lookup on the stripped value, then lower-cased
slash_split_value_map  map, separator='/', join_with=' / '                split, map each token (lower-cased key), rejoin: a list normaliser
pin_by_pattern         pattern, canonical, branches                       if the value matches, replace it with a fixed string
null_if_in             values, case_insensitive=true                      stripped value in the set becomes null
regex_replace          pattern, repl                                      re.sub on every string target
code_normalize         strip_chars_pattern, uppercase=true                drop whitespace and hyphens, upper-case
conditional_null       when_field + when_values_in | when_present         null the targets when another field matches or is present/absent
presence_to_label      true_label='Signed', false_values                  mark to label, false-ish to null
unicode_normalize      form='NFKC'                                        unicodedata.normalize
pad_slash_date         pattern                                            2025/2/7 to 2025-02-07 (zero-pads)
set_constant           value                                              overwrite with a literal, even when the value is null
default_if_empty       value                                              null or blank becomes the literal; non-empty values untouched
era_date_convert       mappings, era_base_years, drop_source_fields=true  era text to ISO into the target field if it parses; drop the raw field

Worked examples (invented data; <IS> = ideographic space U+3000, <null> = null)
case                                       rule                   input                       output
-----------------------------------------  ---------------------  --------------------------  -------------------------
whitespace                                 normalize_whitespace   a= Aoki<IS> Mina            a=Aoki Mina
ideographic spacing                        ideographic_spacing    a=Aoki Mina                 a=Aoki<IS>Mina
width / char map                           char_map               a=x（y）                      a=x(y)
width normalisation                        unicode_normalize      a=１２３                       a=123
default_if_empty                           default_if_empty       a=<null>                    a=No
default_if_empty (blank text)              default_if_empty       a=                          a=No
list split + map                           slash_split_value_map  a=HTN/diabetes              a=hypertension / diabetes
list split (comma: not handled)            slash_split_value_map  a=HTN, diabetes             a=HTN, diabetes
conditional_null (present)                 conditional_null       a=03-1234, b=old            a=03-1234, b=<null>
conditional_null (value)                   conditional_null       a=Self, b=sig               a=Self, b=<null>
era date                                   era_date_convert       raw=S59年3月7日, d=1990-01-01  d=1984-03-07
era date, year one                         era_date_convert       raw=R元年5月10日, d=<null>      d=2019-05-10
era date, unparseable keeps own value      era_date_convert       raw=S5?年, d=1984-04-04      d=1984-04-04
era date, day 31 in a 30-day month passes  era_date_convert       raw=H2年4月31日, d=<null>      d=1990-04-31
value_map                                  value_map              a=Y                         a=Yes
null_if_in                                 null_if_in             a= N/A                      a=<null>
regex_replace                              regex_replace          a=5 days                    a=5
code_normalize                             code_normalize         a=ab-12 34                  a=AB1234
pad_slash_date                             pad_slash_date         a=2025/2/7                  a=2025-02-07
set_constant                               set_constant           a=<null>                    a=Claim
pin_by_pattern (match)                     pin_by_pattern         a=Claim form                a=Medical Claim Form
pin_by_pattern (no match: case differs)    pin_by_pattern         a=claim form                a=claim form
presence_to_label                          presence_to_label      a=x                         a=Signed
no new keys                                set_constant           a=1                         a=1
fields null = every key                    strip_whitespace       a= 1 , b= 2                 a=1, b=2

Order is semantics (same two rules, same input Aoki<IS> Mina)
  normalize_whitespace then ideographic_spacing -> Aoki<IS>Mina
  ideographic_spacing then normalize_whitespace -> Aoki Mina   (the second rule destroys the first rule's work)
A rule that reads another field sees the CURRENT value of that field (trigger 'self', then a value_map renames it to S)
  conditional_null first, value_map after  -> s=<null>
  value_map first, conditional_null after -> s=sig   (the trigger no longer matches)

A typo in a rule type is loud: ValueError: Unsupported postprocess rule type 'strip_whitspace'

The shipping rule set of this demo (Lane A, 11 rules, in order): normalize_whitespace(holderName, witnessName); ideographic_spacing(holderName); era_date_convert(all); value_map(tickMark); default_if_empty(tickMark); unicode_normalize(amount); regex_replace(amount); slash_split_value_map(diagnoses); regex_replace(admissionDays); null_if_in(remarks); conditional_null(admissionDays)
The Lane B rule set (4 rules): normalize_whitespace(witnessName); value_map(tickMark); default_if_empty(tickMark); regex_replace(admissionDays)
```

Exit code: 0

## 5. Merge semantics

Lane B's null replaces Lane A unless the crop failed; the legacy merge hides the miss; each lane has its own rules.

```
$ python3 -B tools/run_demo.py merge
MERGE: the two merges of the two-lane design
SIMULATION: effect sizes are invented

1. Across lanes: override_fields (current service rule) against the older non-null-only merge
   Lane B is the trusted reader for the override fields: its value replaces Lane A's even when it is null,
   except for the fields of a crop whose model call failed (a failed call is not 'the cell is empty').
case                                          Lane A   Lane B         in scope  crop failed  current  legacy   why (current)
--------------------------------------------  -------  -------------  --------  -----------  -------  -------  --------------------------------------------------------------
Lane B reads a value                          wrong-A  right-B        yes       no           right-B  right-B  non-null Lane B value replaces Lane A
Lane B reads null (crop ran, row not inside)  right-A  <null>         yes       no           <null>   right-A  Lane B is the trusted reader: its null replaces Lane A
Lane B null, crop call FAILED                 right-A  <null>         yes       yes          right-A  right-A  crop call failed: a null is not 'empty', Lane A kept
Field outside the override scope              right-A  <null>         no        no           right-A  right-A  field not in the override scope: Lane A value is never touched
Lane B did not return the key                 right-A  (key missing)  yes       no           right-A  right-A  Lane B did not return the key: base kept

   The legacy merge keeps a wrong Lane A value when Lane B returns null, so a crop that misses a layout is silent;
   the current merge makes the miss loud (an empty field). Numbers measured under the legacy rule are not comparable with new runs.

2. Inside one lane: merge_segments (first non-null value in segment order wins; null only if every segment is null)
   segments: topBand {x null, y 'from-top'}; bottomBand {x 'from-bottom', y 'from-bottom'}; extraBand {x, y, z all null}
   merged: y=from-top, x=from-bottom, z=<null>   (y: the earlier band wins when both read something)

3. Each lane applies its OWN rules before the merge (a rule in Lane A's bundle does nothing for a Lane B value)
   Lane A rules normalise whitespace; Lane B raw value 'Kato  Haru ' (two spaces inside, one trailing)
   Lane B profile without the rule: overlay = 'Kato  Haru ' replaces Lane A's clean value
   Lane B profile with the rule   : overlay = 'Kato Haru'
   Try: python3 tools/run_demo.py evaluate --scenario second_lane   (no Lane B rules: tickMark and admissionDays regress)

Trace one document: python3 tools/run_demo.py merge --doc D004 --scenario second_lane_failures --seed 101
```

Exit code: 0

## 6. Trace one document through two lanes

Layout B document: the table crop reads nothing, and that null replaces Lane A's correct value.

```
$ python3 -B tools/run_demo.py merge --doc D004 --scenario second_lane_failures
MERGE: the two merges of the two-lane design
SIMULATION: effect sizes are invented
Trace of D004 (layout B) under scenario second_lane_failures, noise seed 101

field          truth                 A raw               A after A-rules       B crops merged  B after B-rules  final
-------------  --------------------  ------------------  --------------------  --------------  ---------------  --------------------
holderName     Baba<IS>Riko          Baba<IS>Riko        Baba<IS>Riko          (absent)        (absent)         Baba<IS>Riko
birthDate      1954-01-20            1954-01-20          1954-01-20            (absent)        (absent)         1954-01-20
tickMark       No                    <null>              No                    <null>          No               No
amount         45700                 ４５７００               45700                 (absent)        (absent)         45700
diagnoses      migraine / arthritis  migraine/arthritis  migraine / arthritis  (absent)        (absent)         migraine / arthritis
witnessName    Maeda Kaito           Maeda Kaito         Maeda Kaito           Maeda Kaito     Maeda Kaito      Maeda Kaito
admissionDays  12                    12                  12                    <null>          <null>           <null>
remarks        <null>                <null>              <null>                (absent)        (absent)         <null>
birthDateRaw   <null>                S29年1月20日           (absent)              (absent)        (absent)         (absent)

Crop calls: tickCrop: tickMark=<null>; tableCrop: admissionDays=<null>; signCrop: witnessName=Maeda Kaito
Override scope: tickMark, admissionDays, witnessName; protected (failed crops): none
```

Exit code: 0

## 7. Evaluate the raw baseline

Per field, per layout, blank false positives. The format fields are the cheapest to fix.

```
$ python3 -B tools/run_demo.py evaluate --scenario baseline
EVALUATE: scenario baseline
SIMULATION: effect sizes are invented
Whole-page Lane A, no rules, no second lane. The reference.
Seeds 101..103 (3 run(s), counts pooled) | 40 documents x 8 fields per run | reference: the ground truth file

Overall exact: 514/960 (53.5%)

Per field (the count is always next to the rate)
field                   exact  LOW rows  HIGH-wrong rows
-------------  --------------  --------  ---------------
holderName     43/120 (35.8%)    13/120           71/120
birthDate      94/120 (78.3%)    37/120            9/120
tickMark       29/120 (24.2%)    68/120           39/120
amount         54/120 (45.0%)    45/120           33/120
diagnoses      61/120 (50.8%)    38/120           32/120
witnessName    72/120 (60.0%)    62/120            9/120
admissionDays  84/120 (70.0%)    58/120            5/120
remarks        77/120 (64.2%)    42/120           16/120

Per layout
layout            exact
------  ---------------
A       268/528 (50.8%)
B       159/288 (55.2%)
C        87/144 (60.4%)

Blank false positives (the reference is blank, a value was written): 40/141 (28.4%)
Confidence: LOW rows 363/960 (37.8%); escaped HIGH-wrong 214/960 (22.3%)
Cell classes: empty 68, exact 514, false_fill 40, format_only 169, wrong 169

Lowest five documents
document  layout         exact
--------  ------  ------------
D026      A       7/24 (29.2%)
D038      A       7/24 (29.2%)
D011      A       8/24 (33.3%)
D002      A       9/24 (37.5%)
D020      A       9/24 (37.5%)
Simulated wall time per document: 12.0 s (Lane A 12.0 s, Lane B 0.0 s); failed crop calls: 0
```

Exit code: 0

## 8. Evaluate the second lane without Lane B rules

Lane B values arrive unformatted and replace Lane A's clean ones: 22 regressions.

```
$ python3 -B tools/run_demo.py evaluate --scenario second_lane --against shipping_rules
EVALUATE: scenario second_lane
SIMULATION: effect sizes are invented
Second lane with three crops calibrated on layout A, and NO rules in the Lane B profile.
Seeds 101..103 (3 run(s), counts pooled) | 40 documents x 8 fields per run | reference: the ground truth file

Overall exact: 746/960 (77.7%)

Per field (the count is always next to the rate)
field                    exact  LOW rows  HIGH-wrong rows
-------------  ---------------  --------  ---------------
holderName     115/120 (95.8%)    13/120            0/120
birthDate      117/120 (97.5%)     9/120            0/120
tickMark        43/120 (35.8%)    55/120           39/120
amount         111/120 (92.5%)    16/120            0/120
diagnoses      102/120 (85.0%)    20/120            6/120
witnessName     83/120 (69.2%)    36/120           13/120
admissionDays   63/120 (52.5%)    34/120           40/120
remarks        112/120 (93.3%)    10/120            1/120

Per layout
layout            exact
------  ---------------
A       426/528 (80.7%)
B       200/288 (69.4%)
C       120/144 (83.3%)

Blank false positives (the reference is blank, a value was written): 5/141 (3.5%)
Confidence: LOW rows 193/960 (20.1%); escaped HIGH-wrong 99/960 (10.3%)
Cell classes: empty 88, exact 746, false_fill 5, format_only 37, wrong 84

Lowest five documents
document  layout          exact
--------  ------  -------------
D006      B       15/24 (62.5%)
D022      B       15/24 (62.5%)
D025      B       15/24 (62.5%)
D032      B       15/24 (62.5%)
D005      A       16/24 (66.7%)
Simulated wall time per document: 12.0 s (Lane A 12.0 s, Lane B 3.9 s); failed crop calls: 0

Against shipping_rules (baseline seeds 101..103, candidate seeds 201..203)
Regressions (right in every baseline repeat, wrong in every candidate repeat): 22
  D001 tickMark: baseline 1.00 -> candidate 0.00
  D002 tickMark: baseline 1.00 -> candidate 0.00
  D004 admissionDays: baseline 1.00 -> candidate 0.00
  D004 tickMark: baseline 1.00 -> candidate 0.00
  D005 tickMark: baseline 1.00 -> candidate 0.00
  D006 tickMark: baseline 1.00 -> candidate 0.00
  D008 admissionDays: baseline 1.00 -> candidate 0.00
  D020 tickMark: baseline 1.00 -> candidate 0.00
  D021 tickMark: baseline 1.00 -> candidate 0.00
  D022 admissionDays: baseline 1.00 -> candidate 0.00
  D023 admissionDays: baseline 1.00 -> candidate 0.00
  D023 tickMark: baseline 1.00 -> candidate 0.00
  D024 tickMark: baseline 1.00 -> candidate 0.00
  D026 tickMark: baseline 1.00 -> candidate 0.00
  D027 admissionDays: baseline 1.00 -> candidate 0.00
  D027 tickMark: baseline 1.00 -> candidate 0.00
  D031 admissionDays: baseline 1.00 -> candidate 0.00
  D031 tickMark: baseline 1.00 -> candidate 0.00
  D034 tickMark: baseline 1.00 -> candidate 0.00
  D036 tickMark: baseline 1.00 -> candidate 0.00
Improvements (wrong in every baseline repeat, right in every candidate repeat): 1
  by field: witnessName 1
```

Exit code: 0

## 9. Ladder: a symptom

Order of levers for a handwriting problem, with cost and undo.

```
$ python3 -B tools/run_demo.py ladder --symptom handwriting_limit
LADDER: symptom to lever order and cost
SIMULATION: effect sizes are invented
Symptom: Handwriting is misread after crop, DPI and two hint attempts
Owning layer: Model limit
Recommended order (stop as soon as it works for every document; measure every document):
step  lever  name               why                                                                              undo             simulated latency
----  -----  -----------------  -------------------------------------------------------------------------------  ---------------  -----------------------------------------
1     3      Crop, margin, DPI  crop and resolution first                                                        config push      crop height dependent (see crop_margin)
2     4      Second lane        second lane for the field                                                        remove two keys  +0.0 s wall (lanes run concurrently)
3     1      Hint or prompt     two hint attempts, general wording                                               config push      0 s (no extra call)
4     E      Escalation loop    escalation loop: at most 3 rounds, user told at the start of each                n/a              8 runs per arm, about 2 minutes per batch
5     5      Model or effort    a different model only with the owner's approval and a full-set run              config push      +9.6 s wall (every call slower)
6     STOP   Stop and ask       negative result: keep as known failure with LOW, change lever, or ask the owner  n/a              n/a
```

Exit code: 0

## 10. Ladder: measured from a field

The checkbox looks like an empty-read problem but most of its errors are removed by rules first.

```
$ python3 -B tools/run_demo.py ladder --field tickMark
LADDER: symptom to lever order and cost
SIMULATION: effect sizes are invented
Field tickMark under scenario baseline: error classes over seeds 101..103: empty 52, exact 29, format_only 12, wrong 27
Empty reads per layout: A 24/66, B 18/36, C 10/18
Diagnosis: format (a rule-only candidate removes 77 of 91 errors; 14 remain for the next lever)
After the rule lever (scenario shipping_rules) the field reads: exact 106, wrong 14
Re-measured diagnosis: mark_empty (100% of the errors are 'wrong' values of a checkbox: ticked marks that were read empty and then defaulted to No); the next lever follows that symptom: python3 tools/run_demo.py ladder --symptom mark_empty

Symptom: The right characters but a wrong format (width, brackets, spaces, a trailing mark)
Owning layer: Postprocess
Recommended order (stop as soon as it works for every document; measure every document):
step  lever  name              why                                                                        undo                 simulated latency
----  -----  ----------------  -------------------------------------------------------------------------  -------------------  -------------------
1     2      Postprocess rule  a rule computes it from the output: no variance, no model call             config push          0 s (no extra call)
2     1      Hint or prompt    only if no rule can compute it (the model must see something differently)  config push          0 s (no extra call)
3     6      Code              only if no rule type fits: a new type is code                              revert and redeploy  0 s (no extra call)
```

Exit code: 0

## 11. A/A control

The same configuration on both sides: the verdict must not be PASS. One flipped cell is noise-sized.

```
$ python3 -B tools/run_demo.py ab --candidate shipping_rules
A/B: baseline 'shipping_rules' vs candidate 'shipping_rules' (A/A control: the same configuration on both sides)
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  86.6%  90.0%  3.4 pts
Candidate pooled target: 87.9%

Target 'form': within noise

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status        detail
------------------------  ------------  -------------------------------------  ------------  --------------------------------------------
rest of the form                 87.9%  worst baseline 88.1%, spread 1.3 pts   PASS          lower by 0.2 pts, inside the baseline spread
field holderName                 95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                  94.2%  worst baseline 95.0%, spread 5.0 pts   PASS          lower by 0.8 pts, inside the baseline spread
field tickMark                   83.3%  worst baseline 85.0%, spread 7.5 pts   PASS          lower by 1.7 pts, inside the baseline spread
field amount                     95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field witnessName                68.3%  worst baseline 57.5%, spread 17.5 pts  PASS
field admissionDays              91.7%  worst baseline 90.0%, spread 2.5 pts   PASS
field remarks                    92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  1 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  WITHIN_NOISE

Regressing cells (1): D009:witnessName

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- gate violation inside the noise: per-document regressions. Rule: within noise is not a verdict; measure more.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code: 3

## 12. A/B: rules against the raw baseline

A huge gain, yet one document regressed in every repeat: INCONCLUSIVE until someone looks at it.

```
$ python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules
A/B: baseline 'baseline' vs candidate 'shipping_rules'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   50.9%  56.9%  5.9 pts
candidate  86.6%  90.0%  3.4 pts
Candidate pooled target: 87.9%

Target 'form': improved

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status        detail
------------------------  ------------  -------------------------------------  ------------  ------
rest of the form                 87.9%  worst baseline 50.9%, spread 5.9 pts   PASS
field holderName                 95.0%  worst baseline 22.5%, spread 20.0 pts  PASS
field birthDate                  94.2%  worst baseline 75.0%, spread 5.0 pts   PASS
field tickMark                   83.3%  worst baseline 20.0%, spread 10.0 pts  PASS
field amount                     95.0%  worst baseline 40.0%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 47.5%, spread 10.0 pts  PASS
field witnessName                68.3%  worst baseline 50.0%, spread 17.5 pts  PASS
field admissionDays              91.7%  worst baseline 67.5%, spread 5.0 pts   PASS
field remarks                    92.5%  worst baseline 57.5%, spread 17.5 pts  PASS
blank false positives             6.4%  worst baseline 31.9%, spread 10.6 pts  PASS
per-document regressions  1 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  WITHIN_NOISE

Regressing cells (1): D009:witnessName
Improving cells (43): admissionDays 2, amount 8, diagnoses 4, holderName 10, remarks 2, tickMark 16, witnessName 1

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- gate violation inside the noise: per-document regressions. Rule: within noise is not a verdict; measure more.
```

Exit code: 3

## 13. A/B: the same, with the regression accepted in writing

The owner has read the document and accepts it: PASS (not approval).

```
$ python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules --accept D009:witnessName
A/B: baseline 'baseline' vs candidate 'shipping_rules'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   50.9%  56.9%  5.9 pts
candidate  86.6%  90.0%  3.4 pts
Candidate pooled target: 87.9%

Target 'form': improved

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  ---------------------
rest of the form                 87.9%  worst baseline 50.9%, spread 5.9 pts   PASS
field holderName                 95.0%  worst baseline 22.5%, spread 20.0 pts  PASS
field birthDate                  94.2%  worst baseline 75.0%, spread 5.0 pts   PASS
field tickMark                   83.3%  worst baseline 20.0%, spread 10.0 pts  PASS
field amount                     95.0%  worst baseline 40.0%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 47.5%, spread 10.0 pts  PASS
field witnessName                68.3%  worst baseline 50.0%, spread 17.5 pts  PASS
field admissionDays              91.7%  worst baseline 67.5%, spread 5.0 pts   PASS
field remarks                    92.5%  worst baseline 57.5%, spread 17.5 pts  PASS
blank false positives             6.4%  worst baseline 31.9%, spread 10.6 pts  PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS    1 accepted in writing

Regressing cells (1): D009:witnessName [accepted]
Improving cells (43): admissionDays 2, amount 8, diagnoses 4, holderName 10, remarks 2, tickMark 16, witnessName 1

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code: 0

## 14. A/B: rules in the wrong order

The target improves but the field the rules should fix is now worse than the raw baseline.

```
$ python3 -B tools/run_demo.py ab --baseline baseline --candidate rules_wrong_order
A/B: baseline 'baseline' vs candidate 'rules_wrong_order'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   50.9%  56.9%  5.9 pts
candidate  74.7%  78.1%  3.4 pts
Candidate pooled target: 76.0%

Target 'form': improved

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  -----------------
rest of the form                 76.0%  worst baseline 50.9%, spread 5.9 pts   PASS
field holderName                  0.0%  worst baseline 22.5%, spread 20.0 pts  FAIL    worse by 22.5 pts
field birthDate                  94.2%  worst baseline 75.0%, spread 5.0 pts   PASS
field tickMark                   83.3%  worst baseline 20.0%, spread 10.0 pts  PASS
field amount                     95.0%  worst baseline 40.0%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 47.5%, spread 10.0 pts  PASS
field witnessName                68.3%  worst baseline 50.0%, spread 17.5 pts  PASS
field admissionDays              91.7%  worst baseline 67.5%, spread 5.0 pts   PASS
field remarks                    92.5%  worst baseline 57.5%, spread 17.5 pts  PASS
blank false positives             6.4%  worst baseline 31.9%, spread 10.6 pts  PASS
per-document regressions  2 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL

Regressing cells (2): D009:witnessName, D021:holderName
Improving cells (33): admissionDays 2, amount 8, diagnoses 4, remarks 2, tickMark 16, witnessName 1

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: field holderName; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
```

Exit code: 1

## 15. A/B: second lane for the handwriting field, first pass (1 + 1)

One repeat each: a screen, never PASS or FAIL. Gains at least 2 points, so the hint is CONTINUE: audit, then 3 + 3.

```
$ python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName --repeats 1
A/B: baseline 'shipping_rules' vs candidate 'crop_edge'
SIMULATION: effect sizes are invented
Baseline seeds 101..101 | candidate seeds 201..201 | 40 documents x 8 fields per repeat | target: witnessName
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   75.0%  75.0%  0.0 pts
candidate  80.0%  80.0%  0.0 pts
Candidate pooled target: 80.0%

Target 'witnessName': improved

Gates (candidate pooled against the WORST baseline run)
gate                               value  limit                                 status  detail
---------------------------------  -----  ------------------------------------  ------  --------------------------------------------------------------------------------------------------
rest of the form                   91.8%  worst baseline 91.1%, spread 0.0 pts  PASS
field holderName                   95.0%  worst baseline 95.0%, spread 0.0 pts  PASS
field birthDate                    90.0%  worst baseline 97.5%, spread 0.0 pts  CHECK   worse by 7.5 pts (one repeat: look at it in the audit)
field tickMark                     97.5%  worst baseline 85.0%, spread 0.0 pts  PASS
field amount                       92.5%  worst baseline 92.5%, spread 0.0 pts  PASS
field diagnoses                    77.5%  worst baseline 80.0%, spread 0.0 pts  CHECK   worse by 2.5 pts, beyond the spread but under the 5-pt floor (one repeat: look at it in the audit)
field admissionDays                95.0%  worst baseline 90.0%, spread 0.0 pts  PASS
field remarks                      95.0%  worst baseline 97.5%, spread 0.0 pts  CHECK   worse by 2.5 pts, beyond the spread but under the 5-pt floor (one repeat: look at it in the audit)
blank false positives               4.3%  worst baseline 2.1%, spread 0.0 pts   CHECK   worse by 2.1 pts, beyond the spread but under the 5-pt floor (one repeat: look at it in the audit)
per-document regressions (listed)     27  0 unaccepted at 3 + 3                 LISTED  right became wrong on one repeat; one repeat cannot tell noise from a regression

Regressing cells (27): D001:amount, D001:birthDate, D001:witnessName, D005:holderName, D006:remarks, D007:tickMark, D007:witnessName, D008:birthDate, D008:diagnoses, D011:admissionDays, D012:remarks, D013:admissionDays ...
Improving cells (31): admissionDays 4, amount 3, diagnoses 7, holderName 2, remarks 1, tickMark 6, witnessName 8

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- only 1 repeat(s) per side: the noise spread is unknown, so neither PASS nor FAIL is possible. Rule: a first pass is a screen. First-pass hint: CONTINUE: audit the listed documents and outputs, then run 3 + 3 (never automatically).
```

Exit code: 3

## 16. A/B: second lane for the handwriting field (3 + 3)

Target improved beyond the noise band, no gate failed: PASS.

```
$ python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'crop_edge'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  80.0%  87.5%   7.5 pts
Candidate pooled target: 84.2%

Target 'witnessName': improved

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
rest of the form                 93.5%  worst baseline 90.7%, spread 3.2 pts   PASS
field holderName                 95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                  94.2%  worst baseline 95.0%, spread 5.0 pts   PASS    lower by 0.8 pts, inside the baseline spread
field tickMark                   98.3%  worst baseline 85.0%, spread 7.5 pts   PASS
field amount                     95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field admissionDays              95.8%  worst baseline 90.0%, spread 2.5 pts   PASS
field remarks                    92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (2): witnessName 2

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code: 0

## 17. A/B: second lane with Lane B but no Lane B rules

Whole-form FAIL: Lane B values are unformatted and override Lane A.

```
$ python3 -B tools/run_demo.py ab --candidate second_lane
A/B: baseline 'shipping_rules' vs candidate 'second_lane'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  73.1%  78.8%  5.6 pts
Candidate pooled target: 75.6%

Target 'form': worse

Gates (candidate pooled against the WORST baseline run)
gate                              value  limit                                  status  detail
------------------------  -------------  -------------------------------------  ------  --------------------------------------------
rest of the form                  75.6%  worst baseline 88.1%, spread 1.3 pts   FAIL    worse by 12.5 pts
field holderName                  95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                   94.2%  worst baseline 95.0%, spread 5.0 pts   PASS    lower by 0.8 pts, inside the baseline spread
field tickMark                    25.0%  worst baseline 85.0%, spread 7.5 pts   FAIL    worse by 60.0 pts
field amount                      95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                   83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field witnessName                 70.0%  worst baseline 57.5%, spread 17.5 pts  PASS
field admissionDays               50.0%  worst baseline 90.0%, spread 2.5 pts   FAIL    worse by 40.0 pts
field remarks                     92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives              5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  22 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL

Regressing cells (22): D001:tickMark, D002:tickMark, D004:admissionDays, D004:tickMark, D005:tickMark, D006:tickMark, D008:admissionDays, D020:tickMark, D021:tickMark, D022:admissionDays, D023:admissionDays, D023:tickMark ...
Improving cells (1): witnessName 1

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: rest of the form; field tickMark; field admissionDays; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is worse and the bands do not overlap. Rule: a worse target is a failure.
```

Exit code: 1

## 18. A/B: second lane, crops calibrated on layout A

Layout B's table field is empty after the merge: the regression gate fails.

```
$ python3 -B tools/run_demo.py ab --candidate second_lane_rules
A/B: baseline 'shipping_rules' vs candidate 'second_lane_rules'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  86.9%  90.3%  3.4 pts
Candidate pooled target: 88.9%

Target 'form': within noise

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
rest of the form                 88.9%  worst baseline 88.1%, spread 1.3 pts   PASS
field holderName                 95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                  94.2%  worst baseline 95.0%, spread 5.0 pts   PASS    lower by 0.8 pts, inside the baseline spread
field tickMark                   98.3%  worst baseline 85.0%, spread 7.5 pts   PASS
field amount                     95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field witnessName                84.2%  worst baseline 57.5%, spread 17.5 pts  PASS
field admissionDays              68.3%  worst baseline 90.0%, spread 2.5 pts   FAIL    worse by 21.7 pts
field remarks                    92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  7 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL

Regressing cells (7): D004:admissionDays, D008:admissionDays, D022:admissionDays, D023:admissionDays, D027:admissionDays, D031:admissionDays, D040:admissionDays
Improving cells (2): witnessName 2

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: field admissionDays; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code: 1

## 19. A/B: crop margin instead of an edge

Reaches layout B, but taller crops add distractors: the field gate fails.

```
$ python3 -B tools/run_demo.py ab --candidate crop_margin
A/B: baseline 'shipping_rules' vs candidate 'crop_margin'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  88.1%  90.6%  2.5 pts
Candidate pooled target: 89.5%

Target 'form': within noise

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
rest of the form                 89.5%  worst baseline 88.1%, spread 1.3 pts   PASS
field holderName                 95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                  94.2%  worst baseline 95.0%, spread 5.0 pts   PASS    lower by 0.8 pts, inside the baseline spread
field tickMark                   98.3%  worst baseline 85.0%, spread 7.5 pts   PASS
field amount                     95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field witnessName                75.0%  worst baseline 57.5%, spread 17.5 pts  PASS
field admissionDays              82.5%  worst baseline 90.0%, spread 2.5 pts   FAIL    worse by 7.5 pts
field remarks                    92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (2): witnessName 2

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: field admissionDays. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code: 1

## 20. A/B: one edge moved

The cheap, narrow fix: PASS.

```
$ python3 -B tools/run_demo.py ab --candidate crop_edge
A/B: baseline 'shipping_rules' vs candidate 'crop_edge'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  90.3%  93.4%  3.1 pts
Candidate pooled target: 92.3%

Target 'form': improved

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
rest of the form                 92.3%  worst baseline 88.1%, spread 1.3 pts   PASS
field holderName                 95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                  94.2%  worst baseline 95.0%, spread 5.0 pts   PASS    lower by 0.8 pts, inside the baseline spread
field tickMark                   98.3%  worst baseline 85.0%, spread 7.5 pts   PASS
field amount                     95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field witnessName                84.2%  worst baseline 57.5%, spread 17.5 pts  PASS
field admissionDays              95.8%  worst baseline 90.0%, spread 2.5 pts   PASS
field remarks                    92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (2): witnessName 2

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code: 0

## 21. A/B: shared-prompt hint for one field

The target improves; other fields flip deterministically: FAIL.

```
$ python3 -B tools/run_demo.py ab --candidate hint_shared_a --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'hint_shared_a'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  77.5%  90.0%  12.5 pts
Candidate pooled target: 85.0%

Target 'witnessName': improved

Gates (candidate pooled against the WORST baseline run)
gate                              value  limit                                  status  detail
------------------------  -------------  -------------------------------------  ------  --------------------------------------------
rest of the form                  84.4%  worst baseline 90.7%, spread 3.2 pts   FAIL    worse by 6.3 pts
field holderName                  78.3%  worst baseline 92.5%, spread 7.5 pts   FAIL    worse by 14.2 pts
field birthDate                   66.7%  worst baseline 95.0%, spread 5.0 pts   FAIL    worse by 28.3 pts
field tickMark                    83.3%  worst baseline 85.0%, spread 7.5 pts   PASS    lower by 1.7 pts, inside the baseline spread
field amount                      95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                   83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field admissionDays               91.7%  worst baseline 90.0%, spread 2.5 pts   PASS
field remarks                     92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives              6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  17 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL

Regressing cells (17): D001:birthDate, D002:holderName, D004:birthDate, D007:birthDate, D007:holderName, D010:birthDate, D011:birthDate, D012:birthDate, D016:birthDate, D016:holderName, D021:holderName, D026:holderName ...
Improving cells (1): witnessName 1

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: rest of the form; field holderName; field birthDate; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
```

Exit code: 1

## 22. A/B: a hint that names the reported document

The reported document is fixed, three others regress in every repeat: FAIL.

```
$ python3 -B tools/run_demo.py ab --candidate hint_overfit --target witnessName
A/B: baseline 'shipping_rules' vs candidate 'hint_overfit'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: witnessName
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max    spread
---------  -----  -----  --------
baseline   57.5%  75.0%  17.5 pts
candidate  62.5%  72.5%  10.0 pts
Candidate pooled target: 65.8%

Target 'witnessName': within noise

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  --------------------------------------------
rest of the form                 90.7%  worst baseline 90.7%, spread 3.2 pts   PASS
field holderName                 95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                  94.2%  worst baseline 95.0%, spread 5.0 pts   PASS    lower by 0.8 pts, inside the baseline spread
field tickMark                   83.3%  worst baseline 85.0%, spread 7.5 pts   PASS    lower by 1.7 pts, inside the baseline spread
field amount                     95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field admissionDays              91.7%  worst baseline 90.0%, spread 2.5 pts   PASS
field remarks                    92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  3 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL

Regressing cells (3): D001:witnessName, D007:witnessName, D009:witnessName

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code: 1

## 23. A/B: a default for the blank-expected field

Blank false positives explode: FAIL.

```
$ python3 -B tools/run_demo.py ab --candidate rules_default_remarks
A/B: baseline 'shipping_rules' vs candidate 'rules_default_remarks'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  76.2%  80.0%  3.8 pts
Candidate pooled target: 77.7%

Target 'form': worse

Gates (candidate pooled against the WORST baseline run)
gate                              value  limit                                  status  detail
------------------------  -------------  -------------------------------------  ------  --------------------------------------------
rest of the form                  77.7%  worst baseline 88.1%, spread 1.3 pts   FAIL    worse by 10.4 pts
field holderName                  95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                   94.2%  worst baseline 95.0%, spread 5.0 pts   PASS    lower by 0.8 pts, inside the baseline spread
field tickMark                    83.3%  worst baseline 85.0%, spread 7.5 pts   PASS    lower by 1.7 pts, inside the baseline spread
field amount                      95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                   83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field witnessName                 68.3%  worst baseline 57.5%, spread 17.5 pts  PASS
field admissionDays               91.7%  worst baseline 90.0%, spread 2.5 pts   PASS
field remarks                     10.8%  worst baseline 87.5%, spread 10.0 pts  FAIL    worse by 76.7 pts
blank false positives             75.9%  worst baseline 6.4%, spread 4.3 pts    FAIL    worse by 69.5 pts
per-document regressions  31 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL

Regressing cells (31): D001:remarks, D004:remarks, D005:remarks, D006:remarks, D007:remarks, D008:remarks, D009:remarks, D009:witnessName, D010:remarks, D011:remarks, D014:remarks, D015:remarks ...

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: rest of the form; field remarks; blank false positives; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- the target is worse and the bands do not overlap. Rule: a worse target is a failure.
```

Exit code: 1

## 24. A/B: a stronger model

PASS on accuracy; look at the latency line: the owner decides.

```
$ python3 -B tools/run_demo.py ab --candidate strong_model
A/B: baseline 'shipping_rules' vs candidate 'strong_model'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  91.6%  95.3%  3.7 pts
Candidate pooled target: 93.8%

Target 'form': improved

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status  detail
------------------------  ------------  -------------------------------------  ------  ------
rest of the form                 93.8%  worst baseline 88.1%, spread 1.3 pts   PASS
field holderName                 98.3%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                  95.0%  worst baseline 95.0%, spread 5.0 pts   PASS
field tickMark                   90.0%  worst baseline 85.0%, spread 7.5 pts   PASS
field amount                     98.3%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                  88.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field witnessName                90.0%  worst baseline 57.5%, spread 17.5 pts  PASS
field admissionDays              95.8%  worst baseline 90.0%, spread 2.5 pts   PASS
field remarks                    94.2%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  0 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  PASS
Improving cells (1): witnessName 1

Simulated wall time per document: baseline 12.0 s, candidate 21.6 s
VERDICT: PASS
- every gate passed and the target improved beyond the noise band. A PASS is not approval: real documents, latency budget, owner decision and BU pack are outside this simulation.
```

Exit code: 0

## 25. A/B: DPI on a whole-page profile

A dead parameter: same configuration under another name, so the result is an A/A. It does not pass.

```
$ python3 -B tools/run_demo.py ab --candidate dpi_lane_a
A/B: baseline 'shipping_rules' vs candidate 'dpi_lane_a'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   88.1%  89.4%  1.3 pts
candidate  86.6%  90.0%  3.4 pts
Candidate pooled target: 87.9%

Target 'form': within noise

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status        detail
------------------------  ------------  -------------------------------------  ------------  --------------------------------------------
rest of the form                 87.9%  worst baseline 88.1%, spread 1.3 pts   PASS          lower by 0.2 pts, inside the baseline spread
field holderName                 95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                  94.2%  worst baseline 95.0%, spread 5.0 pts   PASS          lower by 0.8 pts, inside the baseline spread
field tickMark                   83.3%  worst baseline 85.0%, spread 7.5 pts   PASS          lower by 1.7 pts, inside the baseline spread
field amount                     95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field witnessName                68.3%  worst baseline 57.5%, spread 17.5 pts  PASS
field admissionDays              91.7%  worst baseline 90.0%, spread 2.5 pts   PASS
field remarks                    92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives             6.4%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  1 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  WITHIN_NOISE

Regressing cells (1): D009:witnessName

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: INCONCLUSIVE
- gate violation inside the noise: per-document regressions. Rule: within noise is not a verdict; measure more.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code: 3

## 26. A/B: the current merge against the legacy merge

Switching to the current null rule exposes crop misses that the legacy merge hid.

```
$ python3 -B tools/run_demo.py ab --baseline second_lane_legacy --candidate second_lane_failures
A/B: baseline 'second_lane_legacy' vs candidate 'second_lane_failures'
SIMULATION: effect sizes are invented
Baseline seeds 101..103 | candidate seeds 201..203 | 40 documents x 8 fields per repeat | target: form
Same frozen documents; only the reader noise is redrawn per repeat.

Noise band of the target (min to max over repeats)
             min    max   spread
---------  -----  -----  -------
baseline   91.6%  93.4%  1.9 pts
candidate  86.6%  91.6%  5.0 pts
Candidate pooled target: 88.8%

Target 'form': within noise

Gates (candidate pooled against the WORST baseline run)
gate                             value  limit                                  status        detail
------------------------  ------------  -------------------------------------  ------------  ------------------------------------------------------------
rest of the form                 88.8%  worst baseline 91.6%, spread 1.9 pts   FAIL          worse by 2.8 pts
field holderName                 95.0%  worst baseline 92.5%, spread 7.5 pts   PASS
field birthDate                  94.2%  worst baseline 95.0%, spread 5.0 pts   PASS          lower by 0.8 pts, inside the baseline spread
field tickMark                   95.0%  worst baseline 97.5%, spread 2.5 pts   PASS          lower by 2.5 pts, inside the baseline spread
field amount                     95.0%  worst baseline 87.5%, spread 10.0 pts  PASS
field diagnoses                  83.3%  worst baseline 80.0%, spread 12.5 pts  PASS
field witnessName                81.7%  worst baseline 82.5%, spread 0.0 pts   WITHIN_NOISE  worse by 0.8 pts, beyond the spread but under the 5-pt floor
field admissionDays              73.3%  worst baseline 87.5%, spread 10.0 pts  FAIL          worse by 14.2 pts
field remarks                    92.5%  worst baseline 87.5%, spread 10.0 pts  PASS
blank false positives             5.0%  worst baseline 6.4%, spread 4.3 pts    PASS
per-document regressions  5 unaccepted  0 = PASS, 1 = WITHIN_NOISE, 2+ = FAIL  FAIL

Regressing cells (5): D008:admissionDays, D021:witnessName, D023:admissionDays, D031:admissionDays, D040:admissionDays

Simulated wall time per document: baseline 12.0 s, candidate 12.0 s
VERDICT: FAIL
- gate failed: rest of the form; field admissionDays; per-document regressions. Rule: take another lever, or the owner accepts the trade-off in writing.
- gate violation inside the noise: field witnessName. Rule: within noise is not a verdict; measure more.
- the target is within the baseline noise band. Rule: a change smaller than the band is not evidence.
```

Exit code: 1

## 27. The escalation loop

View, adjust, predict without the field, audit, repeat or stop. Three rounds, then a negative result.

```
$ python3 -B tools/run_demo.py ladder --escalate
LADDER: symptom to lever order and cost
SIMULATION: effect sizes are invented
ESCALATION LOOP on D005 (reported document, hard for witnessName), signCrop, 8 runs per arm; at most 3 rounds, the user is told at the start of each round. A probe pass is a hypothesis, not a fix.

Step 1. View: control arm and diagnostic arm (the extra viewing field), same session
  control    : 2/8 exact, classes {'exact': 2, 'wrong': 6}
  diagnostic : 8/8 exact, classes {'exact': 8}
  Fisher exact p = 0.0070  ->  observer effect: the viewing aid itself changes behaviour (p < 0.10 with 8+ runs per arm)
  release documents, 8 runs each, control vs diagnostic: D001 6->0, D002 8->0, D004 5->5, D006 6->6, D007 6->6
  The diagnostic arm explains where to look; it never scores and is never shipped (it broke release documents).

Round 1: hint change 'positional wording' (strength 0.25, one change per round, keep the hint file and its hash)
  Step 3. Predict without the field, ONE pass: candidate 3/8 vs same-session baseline 2/8, Fisher p = 1.0000; clearly better (>= +3 exact and p < 0.1): no
  Outcome: dropped after the single pass: not clearly better than the same-session baseline; written down
Round 2: hint change 'step order' (strength 0.40, one change per round, keep the hint file and its hash)
  Step 3. Predict without the field, ONE pass: candidate 4/8 vs same-session baseline 2/8, Fisher p = 0.6084; clearly better (>= +3 exact and p < 0.1): no
  Outcome: dropped after the single pass: not clearly better than the same-session baseline; written down
Round 3: hint change 'scope wording' (strength 0.70, one change per round, keep the hint file and its hash)
  Step 3. Predict without the field, ONE pass: candidate 8/8 vs same-session baseline 2/8, Fisher p = 0.0070; clearly better (>= +3 exact and p < 0.1): yes
  Step 4. Audit, then 5 release documents x 8 runs, baseline -> candidate: D001 6->0, D002 8->8, D004 5->7, D006 6->7, D007 6->8
  Outcome: not effective: release document(s) D001 regressed

STOP after 3 round(s): negative result. Ask the owner: keep as a known failure with LOW confidence, change the lever, or ask about a model change.
Record each round: hint hash, n, exact rates, failure classes, hypothesis (no values), regressing documents.
```

Exit code: 0

## 28. The four traps

Reported document, contagion, a pin from wrong ground truth, empty versus wrong by layout.

```
$ python3 -B tools/run_demo.py traps
TRAPS: four ways a lever looks good and is not
SIMULATION: effect sizes are invented

TRAP 1: fix the reported document (a hint that uses its own characters)
Reported document D005, field witnessName, truth Daito Haru
  baseline reads : <null> | Daito Haru | Dalto Haru   -> 1/3 right
  candidate reads: Daito Haru | Daito Haru | Daito Haru   -> 3/3 right
  On the reported document alone the hint looks like a clean fix. Now the whole set, every document:
regressing document  layout  field        truth       candidate read
-------------------  ------  -----------  ----------  --------------
D001                 A       witnessName  Endo Ren    Enxo Ren
D007                 A       witnessName  Maeda Riko  Maexa Riko
D009                 A       witnessName  Chiba Ren   Chlba Ren
  Documents that regressed in every repeat: 3. Target accuracy 57.5%..75.0% (baseline band) vs 62.5%..72.5% (candidate band): within noise.
  A/B verdict on the whole set: FAIL (3 documents regressed in every repeat; the per-document regression gate is FAIL).
  Rule: a pass on the reported document is a hypothesis; the other documents decide. A hint that names this document's characters is overfitting.

TRAP 2: contagion through a shared prompt (the same general hint, four wordings; target witnessName)
candidate                                     flips other fields  fields moved                 target pooled  regressing cells  verdict
--------------------------------------------  ------------------  ---------------------------  -------------  ----------------  ------------
A/A control (no change)                       -                   -                            68.3%          1                 INCONCLUSIVE
shared-1 (shared prompt)                      yes                 birthDate, holderName        85.0%          17                FAIL
shared-2 (shared prompt)                      yes                 holderName, birthDate        85.0%          15                FAIL
shared-3 (shared prompt)                      yes                 birthDate, diagnoses         85.0%          13                FAIL
shared-4 (shared prompt)                      no                  none                         85.0%          0                 PASS
second lane crop for the field (config only)  n/a                 none (override fields only)  84.2%          0                 PASS
  Baseline target band 57.5%..75.0%. In this simulation 3 of 4 wordings flip other fields (page 5 quotes one case where 3 of 4 did; here the split is set by the hint id). The flips are deterministic: the same cells move in every repeat.
  Rule: any edit of a shared prompt needs the whole-form numbers and an A/A control; one sparse field belongs in a crop, not in the shared prompt.

TRAP 3: a pin copied from wrong ground truth (formTitle; the ground truth file has the same typo on every row)
configuration                                 exact vs ground truth file  exact vs the real form  HIGH rows  HIGH and wrong vs the real form
--------------------------------------------  --------------------------  ----------------------  ---------  -------------------------------
no pin                                                       0/40 (0.0%)          40/40 (100.0%)      40/40                             0/40
pin copied from the ground truth                          40/40 (100.0%)             0/40 (0.0%)      40/40                            40/40
same pin, older validator that skipped rules              40/40 (100.0%)             0/40 (0.0%)       0/40                             0/40
  Ground-truth audit on the no-pin run: primary and validator agree with each other and differ from the ground truth on 40/40 rows: suspect ground truth = True.
  The pin raises the score to 100 percent against the ground truth while the real form is now wrong on every row; with the current service the validator runs the same rules, so it agrees and the wrong title is HIGH.
  With a validator that skipped the rules (the older behaviour page 6 describes) the same pin made every row LOW. Either way: check the reference before copying a value out of it.

TRAP 4: empty vs wrong by layout (field admissionDays: its row sits higher on layout B than the crops assume)
scenario           layout  cells  exact  empty  wrong  false fill
-----------------  ------  -----  -----  -----  -----  ----------
second_lane_rules  A          66     62      1      3           0
second_lane_rules  B          36      0     36      0           0
second_lane_rules  C          18     18      0      0           0
crop_margin        A          66     53      1     12           0
crop_margin        B          36     31      0      5           0
crop_margin        C          18     18      0      0           0
crop_edge          A          66     62      1      3           0
crop_edge          B          36     35      0      1           0
crop_edge          C          18     18      0      0           0

scenario           admissionDays exact (all layouts)  form exact (all fields)  Lane B time    wall
-----------------  ---------------------------------  -----------------------  -----------  ------
second_lane_rules                     80/120 (66.7%)          858/960 (89.4%)        3.9 s  12.0 s
crop_margin                          102/120 (85.0%)          863/960 (89.9%)        5.2 s  12.0 s
crop_edge                            115/120 (95.8%)          893/960 (93.0%)        4.7 s  12.0 s
  Wrong reads scatter; EMPTY reads cluster on one layout: in second_lane_rules admissionDays is 36/36 empty on layout B and fine elsewhere, yet the all-layout figure (80/120 (66.7%)) only looks mediocre. crop_margin reaches layout B but its taller crops add distractors (wrong on layout A rises) and Lane B time; crop_edge moves one edge, reads layout B and keeps the crop under the distractor height. Wall time stays the same while Lane B is faster than Lane A: concurrency hides the cost until it does not.
  Rule: after adding or moving a crop, cross-tabulate empty vs wrong by layout, and render the crop for one document of every layout.
```

Exit code: 0
