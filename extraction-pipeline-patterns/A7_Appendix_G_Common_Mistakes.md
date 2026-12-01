# Appendix G: Common Mistakes

Navigation: Previous: [[Appendix F: Demo Repo Exercise]] | [[Home]] | Next: [[Appendix H: Demo Repo Location and Mapping to Production]]

> AI reader note: use this page to warn a user before they repeat a known mistake and to diagnose a problem they describe. Every row has the mistake, why it hurts and what to do instead. The rows come from the cases of this series (Chapters 1 to 8, told by letter, without ticket ids, job ids or values), from the BU Bugfix agent file, from the probe procedure and from reading the rule engine and the merge code on 2026-11-27. Where a row rests on one case, it says "one case" or names the case letter; where it follows from reading the code and was not run as a case, it says so. Counts and numbers change: re-count before you quote them. The simulator effect sizes are invented (SIMULATION) and are never evidence. The templates are in [[Appendix A: Templates]], the rule types in [[Appendix D: Post-Processing Rule Catalogue]], the stop and gate rules in [[Appendix E: Lever Decision Rules]].

---

## Diagnosis and choice of layer

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Choosing a lever before asking which layer drops or changes the value | The merge, the crop, the model and a rule are different owners; wording cannot reach a merge (Case AE) | Fill the symptom-to-layer worksheet: find the first stage where the value is wrong |
| Reading "empty with HIGH confidence" as a perception problem | It is usually a crop miss on a layout variant or a lane merge that let a null replace a correct value (Case G) | Look at the crop and the merge first; cross-tabulate empty against wrong by layout |
| Believing the report without checking the image | A wrong job id or a form without that field wastes the whole experiment (Case H) | Free checks first: logs, config diff, is the image the right one, one-document smoke |
| Skipping the free checks and running the full set | Hours of model calls for something a log line or a config diff would have shown | Free checks, then a one-document smoke, then the full set |
| Not reproducing on the current base and its current model | In one case the unchanged base already read the document correctly after a model change; the prepared fix shipped nothing (Case L) | Reproduce on the current base first; shipping nothing is a result |
| Reproducing on a different config than the deployed one | You tune a problem that production does not have | Reproduce the reported value on the deployed config before changing anything; send the original bytes and the production page size |
| Fixing the reported document and calling it done | Other documents regress; the aggregate can hide who paid | Judge on every document and list each one that got worse |

## Hints and prompts

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| A hint that contains characters, names or digits from the reported document | It passes the reported case and fails the next one: overfitting (Case AA) | General wording only; ask whether the hint would make sense on a document you have not seen |
| Editing a whole-page prompt to fix one sparse field | The model regenerates every field of the call; unrelated cells move, often the same cells each time (Case J) | Give the field its own reader: a second-lane crop |
| Writing "leave this empty if ..." | The model fills what it can read; in one measured case the instruction changed nothing | Compute the exclusivity with a rule that reads another field (Case AI) |
| Changing more than one thing in a variant | You cannot tell which change worked, and a stop-and-ask condition fires | One change per variant and per round |
| Judging a hint on one run | The same hint scored 15 of 16 in one session and 6 of 16 in another (one case) | At least 8 runs on the reported document, then release documents, in one session back to back with the baseline |
| Appending one sentence to a winning hint | One case lost the win this way | Treat it as a new attempt with a new hash; keep every hint file |
| Not keeping hint files and hashes | A tried wording is tried again; a profile edited during a run contaminates it | One file per attempt, its SHA-256 in the hint record, never edit after the first run |
| Leaving old hint residue in place | An earlier fix added a step that conflicted with the schema description; a kana name was converted instead of kept (Case AF) | Review description, steps and blank branch together; review the Lane B hint with every change to that lane |
| A hint step that depends on something the crop does not contain | The crop cut the helper line and the step could not work (Case AD) | Check that the crop contains what the hint refers to; move the edge before rewriting the text |
| Using a hint on a perception problem | If the model cannot see a stroke, no sentence makes it see | Crop, DPI, second lane or model (levers 3 to 5) |
| Giving no defined answer for "nothing is written" | The model guesses; a first version returned null for a document without the expected marker (Case AC) | State the null branch in the hint |
| Putting a constant or metadata in the prompt | The model sometimes normalises or copies the wrong text | Set it by rule |

## Postprocess rules

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Writing a rule for a misread character | A rule works on text and cannot see the image | Crop, DPI or a second lane; use a rule only for form |
| Copying a pin from ground truth that has a typo | The rule writes the wrong value on every document (Case A) | Confirm the value with the owner; prefer removing the pin; check that no parameter was copied from unconfirmed ground truth |
| Adding a rule only to Lane A when Lane B produces the value | The rule never runs on Lane B's value, which replaces Lane A's (Case K) | Each lane and the validator run the rules of their own bundle: add it to every bundle that returns the field |
| Putting a cross-field rule before the rule that finalises its trigger | `conditional_null` reads the current trigger value; a later map changes what it would have seen | Order: normalise first, cross-field after, defaults last |
| Leaving `fields` null on a broad rule | `regex_replace` rewrites every string key; `normalize_whitespace` turns booleans into "True" and lists into text (read from the code, tested) | List the target fields |
| Using `ideographic_spacing` and `strip_cjk_inner_spaces` on the same field | They do opposite things to the space between two CJK name parts | Pick one convention per field |
| Adding `default_if_empty` without the owner's decision | Every filled blank is a false positive if the ground truth keeps blanks (Case M) | Owner decision recorded; check blank-expected documents |
| Putting a default in Lane B's profile on an override field | Lane B's null becomes the default before the merge and then replaces Lane A's value (follows from the merge order; not run as a case) | Put the default where the final value is owned; test on the merged result |
| Expecting a rule to split a comma separated value into a list | There is no such rule: `slash_split_value_map` rejoins into a string, and a list shape comes from the API (`response_list_fields`) | Shape at the API boundary behind a config key (Case F) |
| Mixed-case keys in `value_map` or `slash_split_value_map` | `value_map` lower-cases the value for the second try, so a key with capitals is missed when the case differs; `slash_split_value_map` always lower-cases tokens (tested) | Use lower-case keys |
| Multi-character keys in `char_map` | The lookup fails with a `KeyError` at run time when a character matches (tested) | One key per character |
| Expecting `era_date_convert` to repair a lost marker or an impossible day | It converts only text the model read verbatim; the day check is 1 to 31 (February 31 passes); the raw field is dropped even when parsing fails (Case L) | Read the raw output first; fix perception with a crop |
| Comparing runs of date-dependent rules across years | `confusable_date_normalize` and `policy_backdating` use today's date | Note the run date; rerun the baseline in the same year |
| Assuming a typo in a rule type is skipped | An unknown type raises an error at run time | Run the whole set after any rule edit; the failure is loud on purpose |

## Crops, lanes, merge and config versus code

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Calibrating a crop on one layout variant | It fails silently on the others: empty cells cluster on one variant (Cases G and Z) | Render the crop for every known variant; add a parity test; cross-tabulate empty against wrong by layout |
| Widening a margin instead of moving one edge | A taller crop reaches the other layout but brings in distractors (demo, SIMULATION; Case AD moved one coordinate) | Change one edge, one margin or one DPI at a time |
| Raising the DPI of a whole-page profile | The profile has no layout region for it to apply to | Use a crop or a second lane |
| Switching on a second lane without its own rules and hint review | Unformatted Lane B values replace clean Lane A values | Give the second profile its own rules, review its hints, and run the validator on the same bundle |
| Using a second lane for many fields | More model calls and latency; wider blast radius (Case AH) | Keep the scope to the fields that need it |
| Different `secondary_override_fields` in the two feature configs | Extraction and validation disagree on what Lane B owns | Keep the list identical in both |
| Expecting a config push for a merge, response-shape or new-rule-type change | Those are code: pull request, tests, build and deployment | Decide config or code first (Chapter 3); a new rule type follows the deployment order |
| Editing the bundled file when the database serves the profile | A database profile item overrides the bundled file; the change does not reach the environment | Push the profile to each environment and verify the effective config |
| Comparing a run measured with the older merge against new runs | The older merge applied only non-null overlay values; the numbers are not comparable (Case AE) | Rerun the baseline on the current merge |

## Measurement and evidence

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Judging on the average | An aggregate gain hid one printed-layout document that got worse (Case AG) | Per-document list before any PASS; name every regressing document and its class |
| No A/A control or baseline spread | A change that did nothing moved wrong-but-HIGH from 12, 13, 13 to 14, 14, 17 (Case AB) | Repeat the baseline; compare against the worst baseline run and the spread |
| Baseline and candidate in different sessions | Results drift between sessions | Interleave them in one session, back to back |
| Arms on different dataset versions | They are not comparable; a draft is never gate evidence | Pin one version in the plan; record its ground-truth hash |
| Launching 3 + 3 automatically | Spends repeats on a candidate that already failed | Run 1 + 1; extra repeats only after an improvement and an audit |
| Quoting a probe pass as a fix | A probe has one document, one profile and a confirmed expected value | Treat it as a hypothesis; run the normal plan, the A/B, the gates and the BU pack |
| Trusting a local run for a rare validator-only effect | One case showed 3 of 40 real jobs and nothing locally; the proof was real jobs after the deploy | Say what a local run cannot show; verify with real jobs |
| Running every input file when only some have ground truth | Unlabelled documents say nothing about accuracy | Run only documents with ground-truth rows; state n of N and the count with a target value |
| Judging a model swap on the reported document only | It read the reported document and regressed 7 of 13 release documents (Case B) | Full-set run and the per-document list |
| Skipping the BU pack | An earlier case of the same form can get worse unnoticed | Read the pack pass separately; no promoted case worse on its confirmed fields |

## The escalation loop

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Entering the loop before Lane B, higher DPI and two hint attempts | Cheaper levers were not tried | Meet the trigger, then tell the user at the start of each round |
| Shipping the diagnostic field | It changes behaviour; in one case it fixed the reported document and broke release documents (Case B) | It is a viewing aid: never in a prediction, schema or profile file |
| Running more than 3 rounds | There is no stop rule left | After 3 rounds, or when the cause is outside wording, write a negative result and ask |
| Pasting or committing values from `raw.txt` | It holds the expected and got values | Keep it local, outside the workspace git repository; record counts, classes and hashes |
| Comparing probe latency with matrix latency | The probe runs sequential calls | Do not quote probe latency |
| Editing a profile while a run uses it | A harness that reads a modified worktree profile can mislabel arms | Use a scratch copy under a new profile id and delete it afterwards, even if the run is killed |
| Waiting for a stuck run | A run with no result after about three times the normal time is stuck | Kill it and record it |
| Taking the viewing aid's explanation as proof | It is the model's own text, written before the answer | Use it to decide where to look; test without the field |

## Stops, decisions and communication

| Mistake | Why it hurts | Do this instead |
|---|---|---|
| Letting a regression go without a written decision | Nobody knows who paid for the gain | A recorded decision with numbers, repeated in the PR description and the message to the reporter |
| Reading PASS as approval for DEV, UAT or production | A smoke, one document or a local run proves none of them | Say what the verdict does not prove |
| Deciding a consumer-facing choice alone | Empty value, type change and stored-job behaviour belong to the owner | Ask, record the answer; if nobody answers, record the safer default and list it as open |
| Not recording a negative result | The next engineer repeats the same levers | Use the negative result record; keep hint hashes and the question put to the owner |
| Quoting counts (rules, profiles, crops) from notes | They change per ticket; the registry and the profiles are the source | Re-count in the current profiles; avoid the number if you cannot |
| Treating the simulator's numbers as evidence | **SIMULATION: effect sizes are invented**; its thresholds are demo choices | Use the demo to learn behaviour; use the repository's gates and your own measurements for decisions |

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[5. Prompts and Hints: What Works and What Does Not]] | [[6. Post-Processing Rules: The Deterministic Lever]] | [[7. The Escalation Loop: Seeing What the Model Sees]] | [[8. Case Studies: Levers That Worked, Failed or Shipped Nothing]] | [[Appendix A: Templates]] | [[Appendix D: Post-Processing Rule Catalogue]] | [[Appendix E: Lever Decision Rules]]

Back to [[Home]]
