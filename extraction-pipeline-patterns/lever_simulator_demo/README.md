# Lever Simulator Demo

A small, dependency-free toolkit (Python 3 standard library only, no network, tested on Python 3.12) that makes one idea runnable:

> Pull the cheapest lever first, measure every document, and stop by rule.

Everything here is **synthetic**: invented documents, invented fields, seeded noise. **SIMULATION: effect sizes are invented.** The demo shows how the levers, the rules, the merge and the verdict logic *behave*; it says nothing about how any real form or model performs. Every output that shows an effect size prints that sentence.

## Quick start

Run from this folder (`lever_simulator_demo/`):

```
python3 -B tools/run_demo.py world                      # the documents, layouts and reader error profiles
python3 -B tools/run_demo.py levers                     # six levers, and the named scenarios (chains of levers)
python3 -B tools/run_demo.py rules                      # 17 real rule types, worked examples, order, traps
python3 -B tools/run_demo.py merge                      # Lane B null vs Lane A; first non-null inside a lane; rules per lane
python3 -B tools/run_demo.py evaluate --scenario baseline
python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName
python3 -B tools/run_demo.py ladder --symptom handwriting_limit
python3 -B tools/run_demo.py traps                      # the four traps
python3 -B -m unittest discover -s tests                # the tests
python3 -B tools/capture_expected.py --check            # EXPECTED_OUTPUT.md is up to date?
```

`EXPECTED_OUTPUT.md` holds the real output of 28 commands (with exit codes), captured by `tools/capture_expected.py`. Seeds are fixed and nothing depends on the date.

Exit codes of `run_demo.py`: 0 ok or PASS, 1 FAIL, 2 bad usage (unknown scenario, symptom or document), 3 INCONCLUSIVE.

## The key moments (exact commands)

| Moment | Command | What to notice |
|---|---|---|
| The cheapest lever | `python3 -B tools/run_demo.py ab --baseline baseline --candidate shipping_rules` | Rules fix formats: a big gain. One document still regressed in every repeat, so the verdict is INCONCLUSIVE until someone reads it. Add `--accept D009:witnessName` to record the owner's written acceptance: PASS (not approval). |
| Rules in the wrong order | `python3 -B tools/run_demo.py ab --baseline baseline --candidate rules_wrong_order` | Same rules, two swapped: the name field is worse than the raw baseline. Order is semantics. |
| A/A control | `python3 -B tools/run_demo.py ab --candidate shipping_rules` | No change on either side, and the verdict is not PASS. The noise band is printed. |
| Staged repeats | `python3 -B tools/run_demo.py ab --candidate crop_edge --target witnessName --repeats 1`, then `--repeats 3` | One repeat per side is a screen: never PASS or FAIL. A gain of at least 2 points says CONTINUE (audit, then 3 + 3); otherwise STOP. |
| Second lane, no Lane B rules | `python3 -B tools/run_demo.py ab --candidate second_lane` | Lane B values arrive unformatted and replace Lane A's clean ones: FAIL. Each lane has its own rules. |
| Crop calibrated on one layout | `python3 -B tools/run_demo.py ab --candidate second_lane_rules` then `python3 -B tools/run_demo.py merge --doc D004 --scenario second_lane_failures` | The table row sits higher on layout B; Lane B reads nothing and its null replaces Lane A's correct value. Wrong reads scatter, empty reads cluster. |
| One edge, not a margin | `python3 -B tools/run_demo.py ab --candidate crop_edge` and `--candidate crop_margin` | The edge move passes. The margin reaches layout B but its taller crops add distractors: FAIL. |
| Contagion | `python3 -B tools/run_demo.py ab --candidate hint_shared_a --target witnessName` | The target improves; other fields flip, deterministically: FAIL. Compare with `hint_shared_b` (another wording of the same hint). |
| Fix the reported document | `python3 -B tools/run_demo.py ab --candidate hint_overfit --target witnessName` | The reported document is fixed; three others regress in every repeat: FAIL. |
| Blank-expected field | `python3 -B tools/run_demo.py ab --candidate rules_default_remarks` | A default turns blanks into values: blank false positives explode. |
| Dead parameter | `python3 -B tools/run_demo.py ab --candidate dpi_lane_a` | DPI on a whole-page profile is not wired: the result is an A/A. |
| Merge rule | `python3 -B tools/run_demo.py ab --baseline second_lane_legacy --candidate second_lane_failures` | The older non-null-only merge hid crop misses; the current null-replaces rule makes them loud. |
| Symptom to lever order | `python3 -B tools/run_demo.py ladder --field tickMark` | Measured from the baseline: rules remove most errors first; the rest are missed marks, a crop problem. |
| Escalation loop | `python3 -B tools/run_demo.py ladder --escalate` | View, adjust, predict without the field, audit. Three rounds, a release document regresses, negative result. |
| All four traps | `python3 -B tools/run_demo.py traps` | Reported document, contagion, a pin copied from wrong ground truth, empty vs wrong by layout. |

## How the demo is built

| File | What it holds |
|---|---|
| `tools/world.py` | 40 invented documents (seed 7): layouts A 22, B 12, C 6; 8 scored fields (name with an ideographic space, a date printed with an era, a checkbox, an amount, a list, a handwriting-like field, a table field that exists on layouts A and B only, a blank-expected field) plus one meta field used by trap 3. The two noisy readers (whole page, crop) with invented per-field, per-layout error profiles; crop geometry (outside = empty, partly inside = clipped, taller than 0.28 of the page = distractors). |
| `tools/levers.py` | `Config` (a profile plus feature config) and the six levers as functions: hint, rules per lane, margin / edge / DPI, second lane with override fields, model, merge mode. The named scenarios. Invented simulated latency. |
| `tools/rules.py` | A re-implementation of 17 of the 23 rule types the service registers, with the same semantics (order, `fields` null, no new keys, unknown type raises). |
| `tools/merge.py` | `merge_segments` (first non-null wins inside a lane), `override_fields` (Lane B overrides Lane A, null included, except fields of a failed crop) and the older non-null-only merge. |
| `tools/evaluate.py` | One simulated run: Lane A, Lane A rules, Lane B crops, Lane B rules, lane merge, validator (same bundle, same rules). Measures per field, per document, per layout; blank false positives; error classes; empty-vs-wrong cross-tab; regression listing; ground-truth audit. |
| `tools/ab.py` | A/A and A/B with seeded repeats, noise band, gates against the worst baseline run, the per-document regression gate, staged repeats, verdict. |
| `tools/ladder.py` | Symptom to lever order and cost; error classes measured from a field; the escalation loop. |
| `tools/run_demo.py` | The eight subcommands. |
| `tools/capture_expected.py` | Regenerates `EXPECTED_OUTPUT.md` (`--check` for the tests). |
| `tools/check_parity.py` | Optional: compares the rule engine and the merges with a real service checkout (needs the service's own Python). |

| Question | Answer |
|---|---|
| Why are runs comparable? | Every cell draws from its own stream seeded by (noise seed, document, lane, field) and always consumes the same four draws, so changing a rate moves a cell only where the rate crosses its fixed draw. A baseline repeat uses seeds 101, 102, 103; a candidate repeat 201, 202, 203. |
| How is a verdict reached? | The docstring of `tools/ab.py` lists the rules. Noise band = min to max over baseline repeats; target improved only if the whole candidate band lies beyond it; gates compare the pooled candidate with the worst baseline run; fewer than 3 repeats can never be PASS or FAIL. |
| What is a regression? | A cell (document, field) that was right in every baseline repeat and is wrong in every candidate repeat. None: PASS. One: WITHIN_NOISE (an A/A control can produce one). Two or more: FAIL. `--accept DOC:FIELD` records a written acceptance. |
| Where does contagion come from? | A hint on the shared whole-page prompt flips two other fields on about 20 percent of the documents, chosen by a hash of the hint id and the document, so the same cells move in every repeat. In this world 3 of the 4 wordings of the same hint do it (the split is set by the hint id; the service-side case that inspired it is one documented case, not a rate). |
| Does the validator matter? | Yes: it re-reads with the same bundle (same hints, same rules, its own noise) and is compared with the final value. A shared bias, such as a contaminating hint or a pin, is read the same way by both, so the wrong value is HIGH. |

## Mapping to production

| Demo | Production |
|---|---|
| `tools/rules.py` | `app/pipeline/postprocess_engine.py` of the service repository (`_RULE_HANDLERS`, `run_postprocess_rules`) |
| `tools/merge.py` `override_fields`, `merge_segments`, `fields_of_failed_crops` | `ConfigurableSegmentedGeminiV3Service.override_fields` and `merge_results` in `app/pipeline/service.py`; `_fields_of_failed_crops` in `app/pipeline/features/extraction.py` |
| Rules per lane, then merge | `GenAIExtractionFeature.execute` in `app/pipeline/features/extraction.py` (Lane A rules, Lane B rules, then `override_fields` with `secondary_override_fields`) |
| Validator runs the bundle rules | `_run_validator` in `app/pipeline/features/confidence.py` |
| `levers.py` `Config` | a bundled profile plus a feature config (`secondary_profile_id`, `secondary_override_fields`) |
| `ladder.py` lever order | the bug-fix procedure in the BU Bugfix agent file (prompt or hint, postprocess, crop or region or DPI, second lane, model or effort, code) |
| `ladder.py escalate` | the field diagnostic probe procedure (`ocr_eval_mlflow/docs/field-diagnostic-probe.md`): control and diagnostic arms, 8 runs per arm, Fisher exact test, at most 3 rounds, release documents decide |
| `ab.py` staged repeats | the BU Bugfix agent, "Staged repeats": 1 + 1 first, 3 + 3 only after improvement and audit, never automatic |

`python3 tools/check_parity.py --service-root <checkout>` (run with the service's own Python) compares the rule engine on every worked example plus the shipping rule sets applied to simulated readings, and the three merge functions on exhaustive and random cases. At the time of writing it reports 0 differences.

## Limits (read before you quote a number)

- Every rate, every latency and every contamination share is invented. The shape of the result (a rule has no variance, a crop edge fixes an empty cluster, a shared prompt moves other fields, an A/A is not PASS) is the lesson; the numbers are not evidence about any real form.
- The rule engine implements 17 of 23 types. Not implemented: `strip_cjk_inner_spaces`, `strip_trailing_cjk_note`, `confusable_date_normalize`, `policy_backdating`, `hk_id_normalize`, `fna_objectives` (product-line specific or dependent on today's date). Era boundaries inside a year are ignored by the world's era printer.
- The validator comparison is a normalised equality (NFKC, case-folded, punctuation and whitespace removed): HIGH or LOW only. The service's comparator has more tiers; see the confidence economics demo.
- The two lanes always run on the same simulated page; there is no image, no tokenisation, no retries, no provider drift. Hint effects are a scale on the misread chance; the drift between sessions that the probe procedure warns about is not simulated (each session here is perfectly reproducible).
- Trap 1 plants collateral damage on three documents: the demo picks the first three documents that the shipping rules read correctly in every baseline repeat, so the regression is attributable. A real over-specific hint does not announce its victims.
- The regression gate allowance of one, the floors (2 points for the rest of the form, 5 points for a field and for blank false positives) and the 2-point first-pass gain are demo choices, not repository thresholds. A PASS is not approval: there is no latency budget, no real document, no owner and no BU pack here.
- With 3 + 3 repeats an A/A can separate by chance. The seeds are fixed, so the printed outcome is stable, not guaranteed for other seeds.
- `EXPECTED_OUTPUT.md` was captured on Python 3.12. Another minor version could change the random streams; regenerate with `python3 -B tools/capture_expected.py`.
