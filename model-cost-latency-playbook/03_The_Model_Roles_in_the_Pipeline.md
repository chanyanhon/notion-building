# 3. The Model Roles in the Pipeline

Navigation: Previous: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[Home]] | Next: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]]

---

**Time:** 5 minutes.
**Say this:** "One document touches up to six model jobs, and each job has its own model setting in its own place with its own order of precedence. Before you change a model, you must be able to say which role you are changing, where its value is read from, which copy of the config is the one that runs, and whether the change needs code or only configuration. And you must re-read the config, because the notes in the repository are older than the code."

## The six roles

Each role is a separate `LLMService` instance, and every call carries a `feature_role` label that appears in the call event. Sources: `app/pipeline/features/extraction.py`, `features/confidence.py`, `confidence/bbox_detection.py` and `classification/service.py` in the service repository.

| Role | `feature_role` | What it does | Calls per document |
|---|---|---|---|
| Primary extraction (Lane A) | `primary` | Reads the whole form or its regions | One per page, or one per active region (derived; page 6) |
| Secondary extraction (Lane B) | `secondary` | Reads focused crops of hard fields on forms that have a second lane | One per active crop region |
| Validator of Lane A | `primary_validator` | Reads the same bundle again, independently | Same count as the Lane A extraction |
| Secondary validator | `secondary_validator` | Reads the Lane B bundle again | Same count as Lane B |
| Bbox detection | `bbox_detection` | Draws boxes for review images | One per review segment |
| Classification | `classification` | Chooses the form type, one call per file | One |

Confidence is binary agreement: exact, canonical or normalized match gives HIGH, fuzzy or none gives LOW. For fields that Lane B owns, the comparison is Lane B's value against the secondary validator's value, and it replaces the Lane A comparison for those fields.

```mermaid
flowchart LR
  D["Document"] --> A["Primary extraction (Lane A)"]
  D --> VA["Validator of Lane A"]
  D --> B["Secondary extraction (Lane B, optional)"]
  D --> VB["Secondary validator (optional)"]
  A --> C{"Compare: HIGH or LOW"}
  VA --> C
  B --> C2{"Compare for Lane B fields"}
  VB --> C2
  C --> M["Merge"]
  C2 --> M
  M --> X["LOW cells exist?"]
  X -->|yes| R["Review image with boxes from bbox detection"]
  D --> BB["Bbox detection starts speculatively"]
  BB --> R
```

Two timing facts matter later. The validators start as a look-ahead while extraction is still running, so validator time overlaps with extraction time. And bbox detection starts before anyone knows whether a LOW cell exists, so the call is made (and cancelled or discarded) even for a clean document.

## Where each model is set

Highest precedence first. All of this is read in the code; none of it is a doc claim.

| Role | Model | Effort | Notes |
|---|---|---|---|
| Primary | call config, then the extraction feature-config item, then the profile's embedded feature block, then the profile `runtime.model`, then `settings.primary_model`, then a code constant | same chain with `runtime.reasoning_effort`, then settings, then constant `low` | The remote overlay (AppConfig) only fills `settings`, so it is the last fallback |
| Secondary (Lane B) | only the Lane B bundle's own `runtime` block, then settings, then constant | same | Does not read the primary feature config |
| Validator | call config, then profile `features.<confidence>.validator_model`, then `settings.validator_model`, then constant | call config, feature block, settings, `low`; the profile `runtime` block is not consulted | A model change in `runtime` does not touch the validator |
| Secondary validator | the Lane B bundle's own confidence feature block, then settings, then constant | same | |
| Bbox | call config, feature block, `settings.bbox_model`, constant | n/a | No JP profile or feature config checked sets `bbox_model`, so the constant applies |
| Classification | classification profile `llm.model`; fallback environment `LLM_MODEL` | profile `llm.reasoning_effort` | Own profile table; read per job (as recorded in the project notes) |

Consequences you can use: a change of `runtime.model` moves the primary and not the validator; a change to a validator needs the feature-config key or the profile's feature block; a change to the bbox model is possible only by adding the key, and a reasoning-family name there silently turns box drawing off (Case CI).

## The state at the time of writing

Class labels used in this series: Model class A is a fast, cheap reader on the `gemini` code path (no effort is sent to it); class B is a small reasoning model; class D is a mid-size reasoning model; class J is the strong reasoning model. Re-read the config before you quote any of this. On the develop checkout, on the three forms that have a second lane (a medical certificate, a medical treatment report and a request form), the primary and the Lane B primary use Model class J at effort `low`, temperature 0, and the validators use Model class A (a fast reader that takes the `gemini` code path and receives no effort). One form, the contracted physician declaration, still has the older roles: Model class A as primary and Model class B at effort `low` as validator. The classification default profile uses Model class D at effort `low`; a second classification profile uses Model class B at effort `low`. Appendix D maps the classes to names.

This arrangement came from a deliberate role swap (Case T): the stronger reasoning model became primary, the cheap reader became validator, and the gains showed up in LOW cells while HIGH precision stayed equal. Some follow-up regressions were format-level (a list separator and a zero-day wording) and were fixed by a per-field character map and a hint rewording, not by another model.

## Code change or config change

| You want to change | Kind | What it needs |
|---|---|---|
| Model id, effort, temperature, image detail | Config only | Git file and the deployed item; no image build |
| Validator or bbox model | Config only | Feature-config key or profile feature block |
| Classification model | Config only | Classification profile item; read per job |
| A new model family that must be routed as reasoning | Code | Prefix list in `llm_service.py` plus a unit test |
| Token budget per effort, retry policy, limiter | Code | `llm_service.py` constants |
| A new response shaping rule | Code | Service change |

Two copies exist: the git copy of the profiles and feature configs, and the deployed copy in the configuration tables. The deployed copy runs. A combined change goes in the order code, then profile, then feature configs, with the current deployed items saved first, as recorded in the release notes of the project. Page 10 and the companion series "Config and Release Governance: Moving Changes from DEV to UAT to PROD Without Surprises" cover the procedure.

## Stale-document examples

- The main knowledge file for the service still presents the older roles as current and the strong model as a candidate. The profiles show the swap. Code wins.
- The same file records a correction saying the newest family is not routed as reasoning. The code has the prefix and a unit test, so the correction is outdated.
- Two configuration docstrings in the classification code say reasoning models are rejected at start-up. The service only logs an informational message and passes the effort on; the default classification profile uses a reasoning-family model (Case CT is a related symptom: a malformed model id returned the fallback class in about 0.3 seconds with no error).
- `is_reasoning()` and `supports_vision()` exist on the service but nothing in the application calls them; the class docstring about a proxy 504 with images does not describe the production path.

## Other services

The eKYC service is a separate TypeScript service. It reads its model from a remote configuration once per warm container (Case Q), so a configuration change takes effect only after a cold start. The service tree in this checkout holds configuration for more than one country; this series reads the JP forms with a second lane and does not cover the others.

## Key takeaways

1. There are six roles, each with its own model setting and its own precedence chain; change the one you mean to change.
2. The validator does not read the profile `runtime` block, and Lane B reads only its own bundle: a single edit never moves all roles.
3. Most model changes are config-only, but a new family prefix, a budget or a retry rule is a code change.
4. The deployed copy of the config runs; the git copy is only the source. Re-read both before you quote the current state.
5. Notes age faster than code. Treat any note that names a current model as a lead.

---

Related: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]] | [[Appendix D: Model Role and Setting Catalogue]]

Navigation: Previous: [[2. Core Idea: A Model Is a Role-Fit Decision Measured on Four Axes]] | [[Home]] | Next: [[4. How Reasoning Models Are Called: Effort, Budgets and Routing]]
