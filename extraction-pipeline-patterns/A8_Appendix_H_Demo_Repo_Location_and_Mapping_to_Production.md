# Appendix H: Demo Repo Location and Mapping to Production

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]

> AI reader note: this page says where the lever simulator demo lives, which demo file mirrors which production code, and where the demo is NOT faithful to production. Use it to answer "does the demo prove X about the real service?" The answer is almost always no: it shows how levers, rules and merges behave; every effect size is invented (SIMULATION). The mapping was verified by reading the files named below on 2026-11-27, and the rule and merge parity was re-checked by running the demo's parity tool with the service's own Python. Re-verify after any change to the service's rule engine or merge.

---

## Where it is

The demo is the folder `lever_simulator_demo/` inside the folder of this series (`notion/extraction-pipeline-patterns/` in the workspace). It is self-contained: copy it anywhere. Nothing in it reads or writes outside its own folder, except `tools/check_parity.py`, which reads a service checkout when you ask it to.

## What you need

- Python 3 (tested on 3.12). Only the standard library; no `pip install`, no network, no cloud login, no credentials.
- A terminal at least 220 columns wide for the A/B gate tables.
- Use `python3 -B` to avoid writing `__pycache__` folders. Run all commands from the `lever_simulator_demo/` folder.

## Layout

```
lever_simulator_demo/
  README.md                 quick start, key moments, mapping, limits (97 lines)
  EXPECTED_OUTPUT.md        real captured output of 28 commands with exit codes
  tools/
    run_demo.py             entry point, 8 subcommands
    world.py                documents, layouts, noisy readers, crop geometry
    levers.py               Config, the six levers, 16 named scenarios, simulated latency
    rules.py                17 of the 23 rule types of the real engine
    merge.py                merge_segments, override_fields, fields_of_failed_crops, legacy merge
    evaluate.py             one simulated run, measures, regression listing, ground-truth audit
    ab.py                   A/A and A/B, noise band, gates, staged repeats, verdict
    ladder.py               symptom to lever order; field diagnosis; escalation loop
    common.py               exit codes, table rendering, the SIMULATION sentence
    capture_expected.py     regenerate or --check EXPECTED_OUTPUT.md
    check_parity.py         optional: compare with a real service checkout
  tests/test_demo.py        98 unittest tests
```

## Run the checks

```
python3 -B -m unittest discover -s tests
python3 -B tools/capture_expected.py --check
```

Expected: `Ran 98 tests ... OK` and `PASS` lines, exit code 0. `EXPECTED_OUTPUT.md` was captured on Python 3.12; another minor version could change the random streams. If `--check` prints FAIL after you changed nothing, say which Python version you use rather than regenerating the file.

The optional parity check needs the service's own Python (the service's dependencies are imported):

```
<service checkout>/.venv/bin/python -B tools/check_parity.py --service-root <service checkout>
```

Run with the service's Python on 2026-11-27 it compared 185 rule cases (every worked example of `run_demo.py rules` plus the shipping rule sets applied to simulated readings) and 374 merge cases (an exhaustive grid and random cases) and printed "0 difference(s)", exit code 0. It also prints that the real engine registers 23 types and the demo implements 17. With a Python that lacks the service's dependencies it stops with an import error and exit code 2.

## How the demo maps to production

| Demo | Production | How faithful |
|---|---|---|
| `tools/rules.py` | `app/pipeline/postprocess_engine.py` of the service repository (`_RULE_HANDLERS`, `run_postprocess_rules`) | 17 of 23 rule types re-implemented, same semantics for what exists: strict list order, `fields` null means every key present, no new keys, an unknown type raises. Verified by the parity check against the real code |
| `tools/merge.py` `override_fields` | `ConfigurableSegmentedGeminiV3Service.override_fields` in `app/pipeline/service.py` | Re-implemented; the parity check compares them on 72 combinations of Lane A value, Lane B value, scope, protection and key presence |
| `tools/merge.py` `merge_segments` | `ConfigurableSegmentedGeminiV3Service.merge_results` in `app/pipeline/service.py` (first non-null wins; concatenated fields) | Re-implemented; compared on 300 random cases. The demo's runs use it for the segments of one lane only |
| `tools/merge.py` `fields_of_failed_crops` | `_fields_of_failed_crops` in `app/pipeline/features/extraction.py` | Re-implemented; compared on two mappings |
| Lane A rules, Lane B rules, then the override merge | `GenAIExtractionFeature.execute` in `app/pipeline/features/extraction.py` (reads `secondary_override_fields` from the feature config) | The order is mirrored; the demo has no real model calls |
| The validator re-reads with the same bundle and rules | `_run_validator` in `app/pipeline/features/confidence.py`, which calls `run_postprocess_rules` with the bundle's rules | Mirrored; the comparison is a plain normalised equality (HIGH or LOW only) |
| `levers.py` `Config` | A bundled profile plus a feature config (`secondary_profile_id`, `secondary_override_fields`) | A simplification of nine profile keys and a feature config to the few that the levers touch |
| `levers.py` lever table and `ladder.py` lever order | The bug-fix procedure in the BU Bugfix agent file (hint or prompt, postprocess, crop or region or DPI, second lane, model or effort, code) | The order is the repository's; the symptom table is the demo's own wording |
| `ladder.py` `escalate` | `ocr_eval_mlflow/docs/field-diagnostic-probe.md` and the agent file's escalation loop; Fisher's test is in `ocr_eval_mlflow/src/ocr_eval_mlflow/diagnostics/field_probe.py` | The shape of the loop is mirrored: two arms, 8 runs per arm, Fisher's exact test, at most 3 rounds, release documents decide. The "clearly better" test and the effect of each round are invented |
| `ab.py` staged repeats | The agent file, "Staged repeats": one baseline and one candidate first, then 3 + 3 only after improvement and audit, never automatic | The staging is mirrored; the gates and floors are demo choices |

Full paths of the production files are relative to `OCR_AWS/vision-document-ocr-service/` for the service and to the workspace root for the others.

## Differences and limits of the demo

| Topic | Demo | Production | Consequence |
|---|---|---|---|
| Rule types | 17 of 23 | 23 registered. Not in the demo: `strip_cjk_inner_spaces`, `strip_trailing_cjk_note`, `confusable_date_normalize`, `policy_backdating`, `hk_id_normalize`, `fna_objectives` (product-line specific or dependent on today's date) | Do not claim a demo result for these six. See [[Appendix D: Post-Processing Rule Catalogue]] |
| Era dates | Boundaries inside a year are ignored by the world's era printer | The real rule has boundary handling | The demo cannot show an era-boundary bug |
| Reader noise | Seeded draws from invented rates per field, layout and lane | Real model behaviour, correlated failures, drift between sessions | Rates and effect sizes are invented. The shape is the lesson |
| Images | None; the two lanes read the same simulated page | Real images, rendering, DPI | DPI on a whole-page profile is simply "not wired" in the demo; a real profile may differ |
| Hint effects | A scale on the misread chance; a shared-prompt hint contaminates 2 other fields in 3 of 4 wordings, chosen by hash | One documented case, not a rate | Do not quote "3 of 4" |
| Validator comparison | Normalised equality | More tiers | HIGH or LOW only; see the confidence economics series |
| Latency | Invented numbers; the lanes are concurrent | Real latency, retries, failed calls | A latency gate is not modelled; "wall time unchanged" is a property of the simulation |
| Gates | One regression of allowance; floors of 2 points (rest of the form) and 5 points (a field, blank false positives); 2-point first-pass gain | The repository's gates and the owner's decision | These are demo choices, not repository thresholds. A PASS is never approval |
| Data | 40 documents, 8 fields, 3 layouts, data seed 7 | Real forms | Small on purpose, so noise is visible |
| Ground truth | Correct, except in trap 3 | May be wrong | Trap 3 shows the consequence of a wrong reference |
| Trap 1 victims | Chosen by the demo so the damage is attributable | A real over-specific hint does not announce its victims | The per-document list is what finds them in real life |

## How to adapt it to your own data

The point of adapting is to ask "what would this lever do on a form shaped like mine?", never to produce an estimate to quote.

1. **Copy the folder** and work in the copy.
2. **Measure, do not guess.** From a real baseline run, count per field and per layout: exact, format-only (right characters, wrong format), wrong, empty. These counts, as rates, replace the invented `fmt`, `wrong` and `empty` values in `RATES_A` (and `RATES_B` if you have a second lane) in `tools/world.py`. Put in only counts and rates; never document values.
3. **Describe your layouts.** Replace `LAYOUT_COUNTS`, the row positions in `ROWS` (fractions of the page height) and `FIELD_KIND` with your form's fields and layout variants. Keep one field with a layout-dependent position if you want to rehearse a crop miss.
4. **Describe your configuration.** In `tools/levers.py`, set the default crops (`CROPS_A`), the override fields (`OVERRIDE`), and the rule sets (`RULES_A`, `RULES_B`) to those of your profiles. Use only rule types that `tools/rules.py` implements; for another rule type, add it to `rules.py` and prove it against the real engine with `check_parity.py`.
5. **Write the scenarios** as named functions in `levers.py` (one per candidate change), and run `ab` as in the exercises: A/A first, then the staged repeats.
6. **Update the tests and the expected output deliberately.** Many of the 98 tests assert the invented numbers of the original world; they will fail when you change the world. Rewrite the assertions you need, then regenerate `EXPECTED_OUTPUT.md` with `python3 -B tools/capture_expected.py` and keep the SIMULATION sentence.
7. **Label everything.** Keep "SIMULATION" in every output that shows an effect size, and say in any page that quotes it that the rates were measured on a baseline run and the effects of the levers are invented.

## Never load real documents

The demo needs counts, not documents. Do not put document values, ground truth rows, job ids, customer data or credentials into the demo folder, its tests or its expected output. If you measure rates from a real run, compute the counts elsewhere and type only the numbers. Keep the adapted copy out of version control if it contains rates that you do not want to publish.

## Data note

All data in the demo is synthetic. Names, dates, amounts and list terms come from small invented word lists; document ids (`D001` and so on) are invented; the "reported document" is a fixed invented document. No real form, customer or ticket is represented.

---

Related: [[9. Live Demo: The Lever Simulator Demo Repo]] | [[Appendix C: Command Reference]] | [[Appendix F: Demo Repo Exercise]] | [[3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules]] | [[6. Post-Processing Rules: The Deterministic Lever]]

Navigation: Previous: [[Appendix G: Common Mistakes]] | [[Home]] | Next: back to [[Home]]
