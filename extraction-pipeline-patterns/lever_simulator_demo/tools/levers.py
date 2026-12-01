"""Levers: functions that change the configuration of the simulated pipeline.

A ``Config`` is the demo's equivalent of a bundled profile plus a feature config: hints, rules per lane,
a second lane with crops and override fields, a model, and a few code-level switches. Each lever is a
function ``Config -> Config`` (the old config is never changed), so a scenario is a readable chain of levers.

All effect sizes live in ``world.py`` and are invented (SIMULATION).
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Callable, Sequence

from world import FIELDS, ROWS, Doc, crop_height, stable_hash

SERVICE_CONCURRENCY = 4        # settings default of max_concurrent_segments in the service (the class fallback is 3; an environment can override)
LANE_A_SECONDS = 12.0          # invented; the bug-fix procedure quotes about 12 s per call for probe batches
CROP_BASE_SECONDS = 3.0        # invented per-crop base time at 300 DPI
CROP_SECONDS_PER_HEIGHT = 6.0  # invented: taller crops carry more image tokens
STRONG_MODEL_FACTOR = 1.8      # invented latency factor of the stronger model
STRONG_MODEL_SCALE = 0.4       # invented: a stronger model keeps 40% of the misreads and empties
CONTAMINATING_HINTS_IN_4 = 3   # 3 of 4 shared-prompt edits flip unrelated fields (one documented case, page 5)
CONTAMINATED_FIELDS = 2        # how many other fields a contaminating hint flips
CONTAMINATED_DOC_PERCENT = 20  # share of documents flipped in each contaminated field


@dataclass(frozen=True)
class Crop:
    """One Lane B crop: a band of the page, calibrated on layout A, read at ``dpi``."""

    name: str
    fields: tuple[str, ...]
    top: float
    bottom: float
    dpi: int = 300


@dataclass(frozen=True)
class Hint:
    """A text hint. ``where`` is ``whole_page`` (shared prompt) or ``crop`` (only the crop's fields)."""

    hint_id: str
    target: str
    strength: float
    where: str = "whole_page"
    specific_doc: str | None = None   # a hint that names one document's own characters
    collateral: tuple[str, ...] = ()  # documents it breaks (deterministic)


@dataclass(frozen=True)
class Config:
    """Profile plus feature config of the simulated pipeline."""

    name: str
    description: str
    hints: tuple[Hint, ...] = ()
    rules_a: tuple[dict, ...] = ()
    rules_b: tuple[dict, ...] = ()
    second_lane: bool = False
    crops: tuple[Crop, ...] = ()
    override_fields: tuple[str, ...] = ()
    margin: float = 0.0
    model: str = "standard"
    dpi_a: int = 200
    crop_fail_rate: float = 0.0
    merge_mode: str = "current"        # current | legacy_non_null
    validator_rules: str = "bundle"    # bundle (current service) | none (older behaviour)

    @property
    def scale(self) -> float:
        return STRONG_MODEL_SCALE if self.model == "strong" else 1.0


# ----------------------------------------------------------------------------- rule sets

ERA_BASE = {"R": 2018, "H": 1988, "S": 1925}
TICK_MAP = {"y": "Yes", "yes": "Yes", "true": "Yes", "n": "No", "no": "No", "false": "No"}

RULES_A: tuple[dict, ...] = (
    {"type": "normalize_whitespace", "fields": ["holderName", "witnessName"]},
    {"type": "ideographic_spacing", "fields": ["holderName"]},
    {"type": "era_date_convert", "fields": None,
     "params": {"mappings": [{"raw_field": "birthDateRaw", "target_field": "birthDate"}], "era_base_years": ERA_BASE}},
    {"type": "value_map", "fields": ["tickMark"], "params": {"map": TICK_MAP}},
    {"type": "default_if_empty", "fields": ["tickMark"], "params": {"value": "No"}},
    {"type": "unicode_normalize", "fields": ["amount"], "params": {"form": "NFKC"}},
    {"type": "regex_replace", "fields": ["amount"], "params": {"pattern": r"[^0-9]", "repl": ""}},
    {"type": "slash_split_value_map", "fields": ["diagnoses"],
     "params": {"map": {"htn": "hypertension", "dm": "diabetes"}, "separator": "/", "join_with": " / "}},
    {"type": "regex_replace", "fields": ["admissionDays"], "params": {"pattern": r"\s*days?$", "repl": ""}},
    {"type": "null_if_in", "fields": ["remarks"], "params": {"values": ["n/a", "none", "-"]}},
    {"type": "conditional_null", "fields": ["admissionDays"],
     "params": {"when_field": "witnessName", "when_present": False}},
)

RULES_B: tuple[dict, ...] = (
    {"type": "normalize_whitespace", "fields": ["witnessName"]},
    {"type": "value_map", "fields": ["tickMark"], "params": {"map": TICK_MAP}},
    {"type": "default_if_empty", "fields": ["tickMark"], "params": {"value": "No"}},
    {"type": "regex_replace", "fields": ["admissionDays"], "params": {"pattern": r"\s*days?$", "repl": ""}},
)

# the crops of the second profile, calibrated on layout A
CROPS_A: tuple[Crop, ...] = (
    Crop("tickCrop", ("tickMark",), 0.26, 0.34),
    Crop("tableCrop", ("admissionDays",), 0.55, 0.70),
    Crop("signCrop", ("witnessName",), 0.76, 0.86),
)
OVERRIDE = ("tickMark", "admissionDays", "witnessName")


# ----------------------------------------------------------------------------- levers

def add_hint(cfg: Config, hint: Hint) -> Config:
    """Lever 1: a hint. On the shared (whole-page) prompt it can move other fields (contagion)."""
    return replace(cfg, hints=cfg.hints + (hint,))


def add_rules(cfg: Config, lane: str, rules: Sequence[dict]) -> Config:
    """Lever 2: postprocess rules, appended in order to the rule list of ONE lane (A or B)."""
    if lane == "A":
        return replace(cfg, rules_a=cfg.rules_a + tuple(rules))
    if lane == "B":
        return replace(cfg, rules_b=cfg.rules_b + tuple(rules))
    raise ValueError("lane must be 'A' or 'B'")


def set_margin(cfg: Config, margin: float) -> Config:
    """Lever 3: grow every crop by ``margin`` (fraction of the page) on both edges."""
    return replace(cfg, margin=margin)


def move_edge(cfg: Config, crop_name: str, top: float | None = None, bottom: float | None = None) -> Config:
    """Lever 3: move one crop's edge (a profile coordinate)."""
    crops = tuple(replace(c, top=top if top is not None else c.top, bottom=bottom if bottom is not None else c.bottom)
                  if c.name == crop_name else c for c in cfg.crops)
    if crops == cfg.crops:
        raise ValueError(f"no crop named {crop_name!r}")
    return replace(cfg, crops=crops)


def set_dpi_lane_a(cfg: Config, dpi: int) -> Config:
    """Lever 3 on a whole-page profile: accepted, but NOT wired into the whole-page path (no effect)."""
    return replace(cfg, dpi_a=dpi)


def enable_second_lane(cfg: Config, crops: Sequence[Crop], override: Sequence[str], rules_b: Sequence[dict] = ()) -> Config:
    """Lever 4: two feature-config keys plus a second profile (crops, Lane B rules)."""
    return replace(cfg, second_lane=True, crops=tuple(crops), override_fields=tuple(override),
                   rules_b=cfg.rules_b + tuple(rules_b))


def set_model(cfg: Config, model: str) -> Config:
    """Lever 5: model or effort (moves every field of both lanes; slower)."""
    if model not in ("standard", "strong"):
        raise ValueError("model must be 'standard' or 'strong'")
    return replace(cfg, model=model)


def set_merge_mode(cfg: Config, mode: str) -> Config:
    """Lever 6 (code): the merge rule itself."""
    if mode not in ("current", "legacy_non_null"):
        raise ValueError("merge mode must be 'current' or 'legacy_non_null'")
    return replace(cfg, merge_mode=mode)


LEVERS: list[dict[str, str]] = [
    {"n": "1", "lever": "Hint or prompt", "function": "add_hint", "lives": "profile `hints` / whole-page user prompt",
     "radius": "whole-page prompt: every field of that call; crop hint: that crop's fields",
     "undo": "config push", "cost": "minutes to write; needs repeats to judge; contagion risk on a shared prompt"},
    {"n": "2", "lever": "Postprocess rule", "function": "add_rules", "lives": "profile `postprocess_rules` (per lane)",
     "radius": "only the named fields, in the lane that holds the rule", "undo": "config push",
     "cost": "no model call, no variance; cannot repair a misread"},
    {"n": "3", "lever": "Crop, margin, DPI", "function": "set_margin / move_edge / set_dpi_lane_a",
     "lives": "profile `layout` (custom regions)", "radius": "the fields of that region", "undo": "config push",
     "cost": "latency grows with crop height; too tall adds distractors; DPI does nothing on a whole-page profile"},
    {"n": "4", "lever": "Second lane", "function": "enable_second_lane",
     "lives": "feature config `secondary_profile_id` + `secondary_override_fields` + a second profile",
     "radius": "only the override fields", "undo": "remove two keys",
     "cost": "one more call per crop (concurrent); needs its own rules; its null replaces Lane A"},
    {"n": "5", "lever": "Model or effort", "function": "set_model", "lives": "feature config or profile `runtime`",
     "radius": "every field of the lane", "undo": "config push",
     "cost": "owner approval, full-set run, slower calls"},
    {"n": "6", "lever": "Code", "function": "set_merge_mode", "lives": "service code (merge, rule engine, response shape)",
     "radius": "every form that uses the code path", "undo": "revert and redeploy",
     "cost": "PR, tests, deployment, then config"},
]


# ----------------------------------------------------------------------------- effects of a config

def whole_page_effects(cfg: Config, docs: Sequence[Doc]) -> tuple[dict[str, float], dict[str, str], frozenset[tuple[str, str]]]:
    """(hint strengths, document-specific hints, forced misreads) that the whole-page reader sees."""
    strengths: dict[str, float] = {}
    specific: dict[str, str] = {}
    forced: set[tuple[str, str]] = set()
    for hint in cfg.hints:
        if hint.where != "whole_page":
            continue
        strengths[hint.target] = max(strengths.get(hint.target, 0.0), hint.strength)
        if hint.specific_doc:
            specific[hint.target] = hint.specific_doc
        for doc_id in hint.collateral:
            forced.add((doc_id, hint.target))
        if is_contaminating(hint):
            for field in contaminated_fields(hint):
                for doc in docs:
                    if doc.truth.get(field) is not None and stable_hash(hint.hint_id, doc.doc_id, field) % 100 < CONTAMINATED_DOC_PERCENT:
                        forced.add((doc.doc_id, field))
    return strengths, specific, frozenset(forced)


def is_contaminating(hint: Hint) -> bool:
    """A shared-prompt edit flips unrelated fields in 3 of 4 variants (decided by the hint id, deterministic)."""
    return (hint.where == "whole_page" and hint.specific_doc is None and not hint.collateral
            and stable_hash(hint.hint_id) % 4 < CONTAMINATING_HINTS_IN_4)


def contaminated_fields(hint: Hint) -> tuple[str, ...]:
    """The other fields a contaminating hint moves, fixed by the hint id."""
    pool = [f for f in FIELDS if f not in ("remarks", "tickMark", hint.target)]
    ranked = sorted(pool, key=lambda f: stable_hash(hint.hint_id, f))
    return tuple(ranked[:CONTAMINATED_FIELDS])


def crop_strengths(cfg: Config) -> dict[str, float]:
    """Hint strengths that apply inside Lane B crops."""
    out: dict[str, float] = {}
    for hint in cfg.hints:
        if hint.where == "crop":
            out[hint.target] = max(out.get(hint.target, 0.0), hint.strength)
    return out


def simulated_latency(cfg: Config) -> dict[str, float]:
    """Invented wall time per document: both lanes run concurrently, crops run in waves of the service limit."""
    factor = STRONG_MODEL_FACTOR if cfg.model == "strong" else 1.0
    lane_a = LANE_A_SECONDS * factor
    lane_b = 0.0
    if cfg.second_lane:
        times = sorted((CROP_BASE_SECONDS + CROP_SECONDS_PER_HEIGHT * crop_height(c.top, c.bottom, cfg.margin)) * (c.dpi / 300.0)
                       for c in cfg.crops)[::-1]
        waves = [times[i:i + SERVICE_CONCURRENCY] for i in range(0, len(times), SERVICE_CONCURRENCY)]
        lane_b = sum(max(w) for w in waves) * factor
    return {"lane_a_s": lane_a, "lane_b_s": lane_b, "wall_s": max(lane_a, lane_b), "crops": float(len(cfg.crops)) if cfg.second_lane else 0.0}


# ----------------------------------------------------------------------------- scenarios

def _baseline(docs: Sequence[Doc]) -> Config:
    return Config("baseline", "Whole-page Lane A, no rules, no second lane. The reference.")


def _shipping(docs: Sequence[Doc]) -> Config:
    return add_rules(_baseline(docs), "A", RULES_A)


def _named(cfg: Config, name: str, description: str, **changes: object) -> Config:
    return replace(cfg, name=name, description=description, **changes)  # type: ignore[arg-type]


SHARED_VARIANTS = ("shared-1", "shared-2", "shared-3", "shared-4")  # four wordings of the same general hint


def shared_hint_config(docs: Sequence[Doc], variant: str, name: str | None = None) -> Config:
    """Shipping rules plus one general hint for witnessName on the shared whole-page prompt."""
    return _named(add_hint(_shipping(docs), Hint(variant, "witnessName", 0.50)), name or f"hint_{variant}",
                  f"A general hint on the shared whole-page prompt for witnessName (wording {variant}).")


def _hint_shared_a(docs):
    return shared_hint_config(docs, "shared-1", "hint_shared_a")


def _hint_shared_b(docs):
    return shared_hint_config(docs, "shared-4", "hint_shared_b")


def _hint_overfit(docs):
    from evaluate import stable_docs
    from world import reported_doc_id
    reported = reported_doc_id(list(docs))
    collateral = tuple(stable_docs(list(docs), "witnessName", exclude=(reported,))[:3])
    return _named(add_hint(_shipping(docs), Hint("overfit", "witnessName", 0.0, specific_doc=reported, collateral=collateral)),
                  "hint_overfit", "A hint that uses the reported document's own characters (trap 1).")


def _rules_wrong_order(docs):
    rules = list(RULES_A)
    rules[0], rules[1] = rules[1], rules[0]
    return _named(replace(_baseline(docs), rules_a=tuple(rules)), "rules_wrong_order",
                  "Same rules, but ideographic spacing runs BEFORE whitespace normalisation: order is semantics.")


def _rules_default_remarks(docs):
    return _named(add_rules(_shipping(docs), "A", [{"type": "default_if_empty", "fields": ["remarks"], "params": {"value": "None given"}}]),
                  "rules_default_remarks", "Shipping rules plus a default for the blank-expected field remarks.")


def _second_lane(docs):
    return _named(enable_second_lane(_shipping(docs), CROPS_A, OVERRIDE), "second_lane",
                  "Second lane with three crops calibrated on layout A, and NO rules in the Lane B profile.")


def _second_lane_rules(docs):
    return _named(enable_second_lane(_shipping(docs), CROPS_A, OVERRIDE, RULES_B), "second_lane_rules",
                  "Second lane with its own rules. Crops are calibrated on layout A only.")


def _second_lane_failures(docs):
    return _named(replace(_second_lane_rules(docs), crop_fail_rate=0.15), "second_lane_failures",
                  "Like second_lane_rules, but 15 percent of the crop calls fail (invented rate).")


def _second_lane_legacy(docs):
    return _named(set_merge_mode(_second_lane_failures(docs), "legacy_non_null"), "second_lane_legacy",
                  "second_lane_failures under the older non-null-only merge.")


def _crop_margin(docs):
    return _named(set_margin(_second_lane_rules(docs), 0.11), "crop_margin",
                  "second_lane_rules with a uniform crop margin of 0.11: reaches layout B, adds distractors and latency.")


def _crop_edge(docs):
    return _named(move_edge(_second_lane_rules(docs), "tableCrop", top=0.42), "crop_edge",
                  "second_lane_rules with ONE edge moved: the table crop starts at 0.42.")


def _strong_model(docs):
    return _named(set_model(_shipping(docs), "strong"), "strong_model", "Shipping rules and the stronger model on every field.")


def _dpi_lane_a(docs):
    return _named(set_dpi_lane_a(_shipping(docs), 300), "dpi_lane_a", "Whole-page DPI raised to 300: not wired, expect no change.")


def _pin_gt_typo(docs):
    pin = {"type": "pin_by_pattern", "fields": ["formTitle"], "params": {"pattern": "Medical Claim", "canonical": "Medical Claim Fom"}}
    return _named(add_rules(_baseline(docs), "A", [pin]), "pin_gt_typo",
                  "A pin copied from a ground truth that has a typo on every row (trap 3).")


SCENARIO_BUILDERS: dict[str, Callable[[Sequence[Doc]], Config]] = {
    "baseline": _baseline,
    "shipping_rules": lambda d: _named(_shipping(d), "shipping_rules", "Baseline plus the Lane A rule set."),
    "hint_shared_a": _hint_shared_a,
    "hint_shared_b": _hint_shared_b,
    "hint_overfit": _hint_overfit,
    "rules_wrong_order": _rules_wrong_order,
    "rules_default_remarks": _rules_default_remarks,
    "dpi_lane_a": _dpi_lane_a,
    "second_lane": _second_lane,
    "second_lane_rules": _second_lane_rules,
    "second_lane_failures": _second_lane_failures,
    "second_lane_legacy": _second_lane_legacy,
    "crop_margin": _crop_margin,
    "crop_edge": _crop_edge,
    "strong_model": _strong_model,
    "pin_gt_typo": _pin_gt_typo,
}


def get_scenario(name: str, docs: Sequence[Doc]) -> Config:
    """Build a named scenario for the given documents."""
    if name not in SCENARIO_BUILDERS:
        raise KeyError(f"unknown scenario {name!r}; choose one of {sorted(SCENARIO_BUILDERS)}")
    return SCENARIO_BUILDERS[name](docs)


def layout_rows_note() -> str:
    """Where the table row sits on each layout (used by the world subcommand)."""
    return "; ".join(f"{k}: {ROWS[k]['admissionDays'][0]:.2f}-{ROWS[k]['admissionDays'][1]:.2f}" if 'admissionDays' in ROWS[k] else f"{k}: absent" for k in ROWS)
