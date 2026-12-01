"""The invented model catalogue: M1..M6. SIMULATION: every number here is made up.

None of these models exists. Names are labels (M1..M6) plus a synthetic API id whose PREFIX decides the
family in ``routing.py``. Prices are ILLUSTRATIVE (per 1M tokens, input / output), token counts per call are
ILLUSTRATIVE assumptions, and no number equals a value recorded anywhere in the repository.

The six models are built so that no single column wins every axis (the point of a four-axis decision):

====  ============================  =====================================================================
M1    cheap JSON-mode reader        fast, cheap, good on print, weaker on handwriting, no effort setting
M2    cheap small reasoning         cheapest reasoning, unstable between repeats, writes defaults in blanks
M3    mid reasoning, stable         accurate and stable, mid latency, mid price
M4    premium reasoning, slow       accurate but slow, expensive, more transient errors, long tail
M5    newest generation             best at low effort; its prefix is MISSING from a stale routing table
M6    older default-family model    no effort, mid price, weakest on blanks and handwriting
====  ============================  =====================================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping

# ----------------------------------------------------------------- field classes and the form layout

CLASSES = ("printed", "number", "handwritten", "blank_box")
# 20 fields per document: 8 printed, 5 numbers, 4 handwritten, 3 boxes whose ground truth is BLANK.
FIELDS_PER_CLASS: Mapping[str, int] = {"printed": 8, "number": 5, "handwritten": 4, "blank_box": 3}
# Share of cells of a class that are "hard" for every model (shared difficulty makes errors correlate).
HARD_SHARE: Mapping[str, float] = {"printed": 0.08, "number": 0.10, "handwritten": 0.20, "blank_box": 0.10}
# Share of a class's errors that fall on hard cells.
ERRORS_ON_HARD = 0.60

# ----------------------------------------------------------------- call kinds (ILLUSTRATIVE assumptions)

# tokens per call: (input, output visible). Reasoning models add hidden reasoning tokens (billed as output).
KIND_TOKENS: Mapping[str, tuple[int, int]] = {
    "whole_page": (2600, 1400),
    "region": (900, 250),
    "bbox": (1400, 200),
}
# latency of a call relative to a whole-page call
KIND_LATENCY_FACTOR: Mapping[str, float] = {"whole_page": 1.0, "region": 0.55, "bbox": 0.40}


@dataclass(frozen=True)
class EffortProfile:
    """How one effort setting changes a model (SIMULATION).

    ``acc_delta`` is added to every class accuracy; latency is for a whole-page call (seconds, lognormal);
    ``reasoning_tokens`` is the mean (and sd) of hidden reasoning tokens per call.
    """

    acc_delta: float
    lat_mean: float
    lat_sd: float
    reasoning_tokens: int = 0
    reasoning_sd: int = 0


@dataclass(frozen=True)
class Model:
    label: str
    api_id: str
    story: str
    accuracy: Mapping[str, float]       # per class, at the reference profile ('low' or 'none')
    consistency: float                  # 0..1: share of repeats that reuse the cell's first draw (1 = fully stable)
    confuser_rate: float                # share of wrong values that are the cell's one "plausible" wrong answer
    transient_rate: float               # per attempt: timeout / 5xx
    price_in: float                     # ILLUSTRATIVE per 1M input tokens
    price_out: float                    # ILLUSTRATIVE per 1M output (and reasoning) tokens
    profiles: Mapping[str, EffortProfile]
    reasoning_capable: bool             # True when the model has an effort setting at all

    def profile(self, key: str) -> EffortProfile:
        if key not in self.profiles:
            raise KeyError(f"{self.label} has no profile {key!r}; known: {sorted(self.profiles)}")
        return self.profiles[key]

    def overall_accuracy(self, delta: float = 0.0) -> float:
        """Weighted accuracy over the 20-field layout at an accuracy delta."""
        total = sum(FIELDS_PER_CLASS.values())
        return sum(FIELDS_PER_CLASS[c] * min(1.0, max(0.0, self.accuracy[c] + delta)) for c in CLASSES) / total


def _reasoning_profiles(low: EffortProfile, medium: EffortProfile, high: EffortProfile,
                        default: EffortProfile | None = None) -> dict[str, EffortProfile]:
    """The provider default (no effort sent) behaves like medium unless a model says otherwise."""
    return {"low": low, "medium": medium, "high": high, "default": default or medium}


MODELS: dict[str, Model] = {
    "M1": Model(
        label="M1", api_id="gx-m1", story="cheap JSON-mode reader: fast, good on print, weaker on handwriting",
        accuracy={"printed": 0.970, "number": 0.950, "handwritten": 0.860, "blank_box": 0.930},
        consistency=0.93, confuser_rate=0.50, transient_rate=0.005, price_in=0.13, price_out=0.52,
        profiles={"none": EffortProfile(0.0, 6.0, 2.0)}, reasoning_capable=False),
    "M2": Model(
        label="M2", api_id="rx-small-m2", story="cheap small reasoning: unstable, fills blank boxes with defaults",
        accuracy={"printed": 0.950, "number": 0.920, "handwritten": 0.800, "blank_box": 0.720},
        consistency=0.55, confuser_rate=0.40, transient_rate=0.010, price_in=0.35, price_out=1.70,
        profiles=_reasoning_profiles(
            EffortProfile(0.0, 9.0, 4.0, 700, 300),
            EffortProfile(0.010, 16.0, 6.0, 2800, 900),
            EffortProfile(0.015, 30.0, 10.0, 8000, 2500)), reasoning_capable=True),
    "M3": Model(
        label="M3", api_id="rx.3-m3", story="mid reasoning, stable: accurate, mid latency, mid price",
        accuracy={"printed": 0.985, "number": 0.970, "handwritten": 0.900, "blank_box": 0.970},
        consistency=0.95, confuser_rate=0.55, transient_rate=0.005, price_in=1.20, price_out=6.00,
        profiles=_reasoning_profiles(
            EffortProfile(0.0, 14.0, 4.0, 900, 300),
            EffortProfile(0.003, 24.0, 7.0, 3500, 1100),
            EffortProfile(0.004, 42.0, 12.0, 9500, 3000)), reasoning_capable=True),
    "M4": Model(
        label="M4", api_id="rx.4-m4", story="premium reasoning: accurate but slow, expensive, more transient errors",
        accuracy={"printed": 0.985, "number": 0.970, "handwritten": 0.900, "blank_box": 0.950},
        consistency=0.80, confuser_rate=0.60, transient_rate=0.030, price_in=9.00, price_out=45.00,
        profiles=_reasoning_profiles(
            EffortProfile(0.0, 40.0, 15.0, 1500, 600),
            EffortProfile(0.005, 70.0, 25.0, 6000, 2000),
            EffortProfile(0.008, 110.0, 40.0, 14000, 6000)), reasoning_capable=True),
    "M5": Model(
        label="M5", api_id="rz-m5", story="newest generation: best at low effort; its prefix is missing in a stale table",
        accuracy={"printed": 0.990, "number": 0.980, "handwritten": 0.930, "blank_box": 0.980},
        consistency=0.95, confuser_rate=0.55, transient_rate=0.010, price_in=1.30, price_out=6.50,
        profiles=_reasoning_profiles(
            EffortProfile(0.0, 12.0, 3.5, 800, 300),
            EffortProfile(0.001, 18.0, 5.0, 2500, 800),
            EffortProfile(0.002, 30.0, 9.0, 7000, 2500),
            # What the model does when NO effort is sent (stale routing): slower and, on this data, worse.
            default=EffortProfile(-0.035, 22.0, 6.0, 2800, 1000)), reasoning_capable=True),
    "M6": Model(
        label="M6", api_id="sx-m6", story="older default-family model: no effort, mid price, weak on blanks",
        accuracy={"printed": 0.940, "number": 0.920, "handwritten": 0.820, "blank_box": 0.850},
        consistency=0.85, confuser_rate=0.50, transient_rate=0.005, price_in=2.80, price_out=11.00,
        profiles={"none": EffortProfile(0.0, 10.0, 3.0)}, reasoning_capable=False),
}


def get_model(label: str) -> Model:
    key = label.upper()
    if key not in MODELS:
        raise KeyError(f"unknown model {label!r}; choose one of {sorted(MODELS)}")
    return MODELS[key]


def parse_spec(spec: str) -> tuple[str, str | None]:
    """'M3:low' -> ('M3', 'low'); 'M1' -> ('M1', None). The effort part is optional."""
    label, _, effort = spec.partition(":")
    return label.upper(), (effort.lower() or None)


def profile_key(model: Model, effort: str | None, family_reasoning: bool) -> str:
    """Which profile applies when the CLIENT sends ``effort`` (None means no effort on the wire).

    * a reasoning-family request carries an effort: that profile;
    * a reasoning-capable model reached through a non-reasoning route sends NO effort: the 'default' profile;
    * a model without an effort setting has the single 'none' profile.
    """
    if not model.reasoning_capable:
        return "none"
    if family_reasoning and effort:
        return effort
    return "default"


def call_cost(model: Model, kind: str, profile: EffortProfile) -> float:
    """ILLUSTRATIVE cost of one call in currency units: tokens x price / 1M (reasoning tokens bill as output)."""
    tokens_in, tokens_out = KIND_TOKENS[kind]
    return (tokens_in * model.price_in + (tokens_out + profile.reasoning_tokens) * model.price_out) / 1_000_000


@dataclass(frozen=True)
class FormTemplate:
    """Call structure of an invented form (SIMULATION; real region counts drift with every profile).

    ``lane_a_regions == 0`` means a whole-document profile: one call per page.
    ``bbox_per_page`` is 2 for a scan reviewed as two halves, else 1.
    """

    name: str
    pages: int
    lane_a_regions: int
    lane_b_regions: int
    bbox_per_page: int = 1
    note: str = ""


FORMS: dict[str, FormTemplate] = {
    "form_w": FormTemplate("form_w", 1, 0, 0, 1, "whole document only, no second lane"),
    "form_x": FormTemplate("form_x", 1, 0, 5, 1, "whole-document lane A plus 5 focused crops"),
    "form_y": FormTemplate("form_y", 1, 0, 7, 1, "whole-document lane A plus 7 focused crops"),
    "form_z": FormTemplate("form_z", 1, 2, 1, 1, "2 segments in lane A, 1 crop in lane B"),
    "form_s": FormTemplate("form_s", 1, 6, 0, 2, "6 regions, no lane B, an A3-style scan reviewed in two halves"),
}


def get_form(name: str) -> FormTemplate:
    if name not in FORMS:
        raise KeyError(f"unknown form {name!r}; choose one of {sorted(FORMS)}")
    return FORMS[name]


@dataclass(frozen=True)
class RoleSetting:
    """One role in a profile: a model label and an optional effort ('low' | 'medium' | 'high')."""

    model: str
    effort: str | None = None

    def spec(self) -> str:
        return f"{self.model}:{self.effort}" if self.effort else self.model


@dataclass(frozen=True)
class Profile:
    """The model settings of one pipeline profile (SIMULATION): the five roles that make LLM calls."""

    form: str
    primary: RoleSetting
    validator: RoleSetting
    secondary: RoleSetting | None = None
    secondary_validator: RoleSetting | None = None
    bbox: RoleSetting | None = None
    llm_bbox_detection: bool = True
    extra: Mapping[str, str] = field(default_factory=dict)
