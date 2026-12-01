# 3. The Anatomy of a Pipeline: Lanes, Profiles and Merge Rules

Navigation: Previous: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[Home]] | Next: [[4. Regions, Crops and Resolution]]

---

**Time:** 6 minutes.
**Say this:** "Before you pull a lever, know where it lives. A lane is one run of the same service class with one profile. A profile is one JSON file with nine keys. A feature config switches a second lane on with two keys. The merge is code, and its null rule decides whether a crop miss is silent or loud. Config or code: if it is in the JSON it is config, if it is in the merge or the rule engine it is code."

## The pieces

| Piece | What it is | Where it lives |
|---|---|---|
| Lane | One run of the extraction service over the whole input, driven by one bundled profile | `app/pipeline/service.py` (class `ConfigurableSegmentedGeminiV3Service`) |
| Lane A (primary) | The form's main profile. For most forms in the repository it is whole-page (one model call per page); some forms are segmented into regions | `resources/bundled_profiles/` |
| Lane B (secondary, optional) | A second profile of the same class that reads only a few high-resolution crops and only a few fields | A separate bundled profile; switched on in the feature config |
| Validator | A second reader that re-reads the document with the same bundle and its own model; it feeds the HIGH and LOW decision | `app/pipeline/features/confidence.py` |
| Feature config | One JSON per country and form per feature: names the profile, model, effort, and optional second lane | `resources/feature_configs/<country>#<form>/` and a database item with the same shape |
| Postprocess rules | An ordered list of deterministic rules inside each profile | `postprocess_rules` in the profile; engine in `postprocess_engine.py` |

A lane is not a different program. Lane A and Lane B are the same service class, built twice, with different bundles, models and settings.

## What a bundled profile contains

Every bundled profile is one self-contained JSON file. At the time of writing there are 25 bundled profiles (15 segmented and 10 whole-page), and every one has these nine top-level keys (two of them also carry an `evaluation` key). Counts change; re-count before quoting them.

| Key | What it holds | Lever it belongs to |
|---|---|---|
| `profile` | Profile id, description, pipeline group (`whole_document_llm` or `segmented_llm`), form name | none |
| `runtime` | Model, reasoning effort, image detail, temperature, minimum fields per segment | model or effort |
| `postprocess` | A switch for contract-model normalisation (the rules engine is the real postprocess) | rule |
| `schema` | The ordered list of fields with name, type and description; builds the structured response | prompt (descriptions are sent to the model) |
| `postprocess_rules` | Ordered list of `{type, fields, params}` | rule |
| `layout` | Grid or custom regions with normalised boxes and DPI; empty for whole-page profiles | crop |
| `hints` | Per segment, per field hint text; empty for whole-page profiles | hint |
| `prompt` | System prompt, optional whole-page user prompt, instruction lines, segment header template | prompt |
| `features` | Embedded defaults for extraction and confidence-validation features | model or effort, review regions |

Two facts that matter for tuning:
- **Whole-page mode is detected, not declared.** A profile is whole-page when it has no segment hints and has a prebuilt user prompt. In that mode the user prompt is sent as is, so the per-field text lives inside that prompt, and the diagnostic probe of page 7 cannot work on it.
- **The keys under `hints` decide which fields a segment is asked for.** Removing a hint key removes the field from that segment's output at once.

For segmented profiles the user prompt is assembled from the instruction lines, a fixed "fields to extract" marker, and for each field its name followed by its hint, or a fallback sentence if there is no hint.

## How the second lane is switched on

Lane B is switched on by two keys in both feature configs (extraction and confidence validation): `secondary_profile_id` and `secondary_override_fields`. The list in the confidence config must equal the list in the extraction config. Remove both keys and the form is single-lane again, with the old code path unchanged. Both keys are config, so adding or removing a second lane is a config change, not a code change.

## The run and the merge order

```mermaid
flowchart TD
  I[Input image or PDF] --> A["Lane A: whole page or bands"]
  I --> B["Lane B: crops at higher DPI"]
  A --> RA["Lane A own postprocess rules"]
  B --> MB["Merge crops inside Lane B: first non-null wins"]
  MB --> RB["Lane B own postprocess rules"]
  RA --> M["Merge: Lane B value replaces Lane A for override fields"]
  RB --> M
  M --> OUT["Fields to consumer"]
  M --> V["Validator: re-read with its own rules, then compare"]
  V --> L["HIGH or LOW per field"]
```

In words, as the code does it today:

1. Both lanes run concurrently, so the wall time is about the slower of the two, not the sum.
2. Each lane applies **its own** postprocess rules to its own raw values **before** the merge. A rule that exists only in Lane A's profile does nothing for a value that Lane B produced.
3. The override scope is the `secondary_override_fields` list; if the list is absent, all schema fields of the second profile.
4. For each field in scope, Lane B's value replaces Lane A's value, **even when Lane B returned null**. Keys outside the scope are never touched.
5. Failed-crop protection: if the model call for a crop raised an error, the fields of that crop are protected. For them only a non-null Lane B value is applied; a null never clears Lane A, because a failed call is not "the cell is empty".
6. Inside one lane, several segments are merged differently: the first non-null value in segment order wins; a field is null only if every segment returned null. Overlapping bands therefore let an earlier band win when both read something.

The validator also applies its bundle's postprocess rules, so the primary reading and the validator reading are put in the same format before comparison. A Lane B field has its own second validator run on the same crops. Confidence itself belongs to "Confidence and Review Economics: Turning HIGH and LOW into Workload and Risk".

**Why the null rule matters (Case AE).** An older merge applied only non-null overlay values. Then a crop that ran, returned nothing and was wrong to do so left a wrong whole-page value in place. The current merge lets the trusted reader win, with failed-call protection. Results measured before that change were produced with the old rule and are not comparable with new runs.

## What a lane never does

- It never moves a field between lanes by itself: only fields in the override scope are overridden.
- The list shape of a field (`response_list_fields`) is not a lane feature. The executor only records the list in the job metadata, and the API shapes the text into a list when it returns the result. Inside the pipeline everything stays text, because the confidence comparison works on text.

## Config versus code

| It is config if... | It is code if... |
|---|---|
| The change is a value in a profile or a feature config: a hint, a rule entry, a crop box, a DPI, a model name, the two second-lane keys | The change is in `service.py`, `features/*.py`, `postprocess_engine.py` or the response shaping: the merge rule, a new rule type, how errors are handled |
| It can be reverted by pushing the previous JSON | It needs a pull request, tests, a build and a deployment |
| It reaches an environment with a config push | It reaches an environment with a deployment, and then possibly also a config push |

Two gotchas for the PM and for the engineer:
- The database holds both kinds of configuration (profile items and feature configs), and a profile item in the database overrides the bundled file. A hint change in the bundled file reaches an environment only after the profile is pushed to that environment.
- A new rule type, a new merge behaviour or a new response shape is code plus config, so it follows the deployment order, not just a config push.

## Key takeaways

1. A lane is one profile run by the same service class; Lane B is a second profile for a few fields, switched on by two keys in both feature configs.
2. A profile has nine keys; each lever lives in exactly one of them, which is how you tell what a change touches.
3. Each lane and the validator run their own postprocess rules; the merge then lets Lane B's value, null included, replace Lane A's for override fields, with failed-crop protection.
4. Anything in the JSON is config and reversible by a push; anything in the merge, the rule engine or the response shaping is code.
5. Numbers about fields, crops and rules change per ticket: re-count in the current profiles.

---

Related: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[4. Regions, Crops and Resolution]] | [[6. Post-Processing Rules: The Deterministic Lever]] | [[Appendix H: Demo Repo Location and Mapping to Production]]

Navigation: Previous: [[2. Core Idea: Pull the Cheapest Lever First and Measure Every Document]] | [[Home]] | Next: [[4. Regions, Crops and Resolution]]
