"""Deterministic synthetic documents, noisy readers and named scenarios.

Nothing here is real. Field names are invented insurer-style fields, every value is
generated from small invented word lists, and the generator is seeded, so the same
call always returns the same cells.

Model
-----
* A frozen set of ground-truth documents (``make_truth``; fixed data seed).
* Two noisy readers, the *primary* and the *validator*, each described by a
  ``ReaderModel`` (per-field error and format-variant rates). Each reading of a
  cell draws its random numbers from a stream seeded by (seed, document, field,
  reader), always in the same order. Changing a rate therefore moves a cell only
  where the rate crosses its fixed draw: scenarios are paired, not re-rolled.
* A *noise seed* stands for one repeat of a run. Repeats keep the documents and
  redraw the reader noise, like repeating a language-model run on a frozen dataset.

Reader noise classes (what they do to the comparator):

* ``err``   - a wrong value (character confusion, dropped word, flipped box).
* ``slip``  - amount only: a misplaced decimal or thousands separator. The service
              comparator calls it a normalised match because it strips punctuation.
* ``gap``   - a format difference that NO comparator tier removes (currency sign,
              apostrophe, abbreviation, word order).
* ``soft``  - a difference that only the normalised tier removes (case, separators).
* ``canon`` - a difference that the canonical tier removes (full-width digits,
              date separators, padding, name spacing).
* ``blank_fill`` - the reader writes a default into a field that is blank in the
              ground truth.

Missing output is the empty string everywhere (null and empty are one reading).
"""

from __future__ import annotations

import dataclasses
import random
from dataclasses import dataclass, field
from typing import Mapping

FIELDS = (
    "policyNo",
    "claimantName",
    "claimDate",
    "amount",
    "hospitalName",
    "diagnosisText",
    "checkbox",
    "remarks",
)
LAYOUTS = ("A", "B", "C")
DEFAULT_DOCS = 60
DATA_SEED = 7
DEFAULT_SEED = 1

_FIRST = ["Alder", "Brisa", "Corvin", "Delphi", "Emrys", "Faye", "Galen", "Hollis", "Iona", "Joren", "Kestra", "Lior"]
_LAST = ["Ashgrove", "Bellweather", "Cobblestone", "Dunmore", "Eastfield", "Fairlight", "Greywick",
         "Hartwell", "Ironside", "Juniper", "Kingsley", "Larkspur"]
_HOSP_PREFIX = ["St. Mary's", "North Harbor", "Riverside", "Oak & Pine", "Greenfield", "Lakeview", "Cedar Point", "Bayside"]
_HOSP_SUFFIX = ["Clinic", "Hospital", "Medical Center", "Surgery"]
_DIAG_WORDS = ["acute", "chronic", "left", "right", "wrist", "ankle", "fracture", "sprain", "strain", "lumbar",
               "cervical", "inflammation", "observation", "follow-up", "review", "treatment", "physiotherapy", "recovery"]
_REMARKS = ["see attached", "urgent", "duplicate submission", "resubmitted", "second opinion"]
_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

_DIGIT_CONFUSION = {"0": "6", "1": "7", "2": "7", "3": "8", "4": "9", "5": "6", "6": "5", "7": "1", "8": "3", "9": "4"}
_LETTER_CONFUSION = {
    "a": "o", "b": "h", "c": "e", "d": "o", "e": "c", "f": "t", "g": "q", "h": "n", "i": "l",
    "j": "i", "k": "h", "l": "i", "m": "n", "n": "h", "o": "a", "p": "q", "q": "g", "r": "n",
    "s": "e", "t": "f", "u": "v", "v": "u", "w": "v", "x": "k", "y": "v", "z": "s",
}
_BLANK_DEFAULTS = {"checkbox": "N", "remarks": "n/a"}


# --------------------------------------------------------------------------- models

def _rates(default: float = 0.0, **per_field: float) -> dict[str, float]:
    unknown = set(per_field) - set(FIELDS)
    if unknown:
        raise ValueError(f"unknown fields in rate table: {sorted(unknown)}")
    table = {name: default for name in FIELDS}
    table.update(per_field)
    return table


@dataclass(frozen=True)
class ReaderModel:
    """Per-field noise rates of one reader (probabilities between 0 and 1)."""

    err: Mapping[str, float]
    canon: Mapping[str, float]
    soft: Mapping[str, float]
    gap: Mapping[str, float]
    slip: Mapping[str, float]
    blank_fill: Mapping[str, float]


@dataclass(frozen=True)
class Scenario:
    """A named condition: two readers plus structural failure modes."""

    name: str
    description: str
    comparator: str                      # default comparator for this scenario
    primary: ReaderModel
    validator: ReaderModel
    shared_error: Mapping[str, float] = field(default_factory=dict)       # both readers make the SAME wrong read
    truncate_doc: float = 0.0            # share of documents where the validator output is cut short
    truncate_missing: float = 0.0        # of those, share where the validator returns nothing at all
    region_miss: Mapping[str, Mapping[str, float]] = field(default_factory=dict)  # layout -> field -> P(primary empty)


PRIMARY = ReaderModel(
    err=_rates(0.0, policyNo=0.02, claimantName=0.04, claimDate=0.03, amount=0.03, hospitalName=0.04,
               diagnosisText=0.12, checkbox=0.03, remarks=0.03),
    canon=_rates(0.08),
    soft=_rates(0.012),
    gap=_rates(0.005),
    slip=_rates(0.0, amount=0.01),
    blank_fill=_rates(0.0, checkbox=0.05, remarks=0.04),
)

CHEAP_VALIDATOR = ReaderModel(
    err=_rates(0.0, policyNo=0.04, claimantName=0.07, claimDate=0.05, amount=0.05, hospitalName=0.06,
               diagnosisText=0.15, checkbox=0.05, remarks=0.05),
    canon=_rates(0.10),
    soft=_rates(0.06),
    gap=_rates(0.01, amount=0.06, hospitalName=0.08),
    slip=_rates(0.0, amount=0.03),
    blank_fill=_rates(0.0, checkbox=0.15, remarks=0.03),
)

STRONG_VALIDATOR = ReaderModel(
    err=_rates(0.0, policyNo=0.012, claimantName=0.025, claimDate=0.015, amount=0.015, hospitalName=0.02,
               diagnosisText=0.05, checkbox=0.015, remarks=0.015),
    canon=_rates(0.10),
    soft=_rates(0.03),
    gap=_rates(0.005, amount=0.02, hospitalName=0.03),
    slip=_rates(0.0, amount=0.01),
    blank_fill=_rates(0.0, checkbox=0.02, remarks=0.01),
)


def _build_scenarios() -> dict[str, Scenario]:
    baseline = Scenario(
        name="baseline",
        description="Cheaper validator, deployed (service) comparator. The reference condition.",
        comparator="service", primary=PRIMARY, validator=CHEAP_VALIDATOR,
        shared_error={"policyNo": 0.01, "claimantName": 0.01, "diagnosisText": 0.03},
    )
    scenarios = [
        baseline,
        dataclasses.replace(
            baseline, name="stronger_validator",
            description="Same primary, stronger validator: fewer validator errors, fewer default fills.",
            validator=STRONG_VALIDATOR,
        ),
        dataclasses.replace(
            baseline, name="stricter_comparator",
            description="Baseline readers, experiment-side comparator (exact + canonical only; no normalised tier).",
            comparator="experiment",
        ),
        dataclasses.replace(
            baseline, name="normalisation_fix",
            description="A deterministic post-process applied to both lanes removes the soft and gap format noise.",
            primary=dataclasses.replace(PRIMARY, soft=_rates(0.0), gap=_rates(0.0)),
            validator=dataclasses.replace(CHEAP_VALIDATOR, soft=_rates(0.0), gap=_rates(0.0)),
        ),
        dataclasses.replace(
            baseline, name="shared_bias",
            description="Baseline plus cells where BOTH readers make the same wrong read (agreement is not truth).",
            shared_error={"policyNo": 0.06, "claimantName": 0.05, "amount": 0.04, "diagnosisText": 0.10},
        ),
        dataclasses.replace(
            baseline, name="truncated_validator",
            description="The validator output is cut short on 30 percent of documents (half return nothing at all).",
            truncate_doc=0.30, truncate_missing=0.5,
        ),
        dataclasses.replace(
            baseline, name="region_miss",
            description="Extraction misses the amount region on layout variants B and C (empty, not wrong-looking).",
            region_miss={"B": {"amount": 0.9}, "C": {"amount": 1.0}},
        ),
    ]
    return {scenario.name: scenario for scenario in scenarios}


SCENARIOS: dict[str, Scenario] = _build_scenarios()


def get_scenario(name: str) -> Scenario:
    """Return a named scenario or raise ``KeyError`` with the valid names."""
    try:
        return SCENARIOS[name]
    except KeyError:
        raise KeyError(f"unknown scenario {name!r}; choose one of {sorted(SCENARIOS)}") from None


# --------------------------------------------------------------------------- ground truth

@dataclass(frozen=True)
class Cell:
    """One field of one document: both readings and the ground truth."""

    doc: str
    layout: str
    field: str
    primary: str
    validator: str
    truth: str


def layout_for(index: int) -> str:
    """Layout variant by position: 60 percent A, 35 percent B, 5 percent C (3 of 60 documents)."""
    position = index % 20
    return "A" if position < 12 else ("B" if position < 19 else "C")


def make_truth(index: int, data_seed: int = DATA_SEED) -> dict[str, str]:
    """Invented ground-truth values for document ``index``."""
    rng = random.Random(f"truth|{data_seed}|{index}")
    year, month, day = rng.choice([2025, 2026]), rng.randint(1, 12), rng.randint(1, 28)
    checkbox = rng.choices(["Y", "N", ""], weights=[35, 25, 40])[0]
    remarks = rng.choice(_REMARKS) if rng.random() < 0.30 else ""
    words = rng.sample(_DIAG_WORDS, rng.randint(3, 5))
    return {
        "policyNo": f"POL-{rng.randint(2020, 2026)}-{rng.randint(100000, 999999)}",
        "claimantName": f"{rng.choice(_FIRST)} {rng.choice(_LAST)}",
        "claimDate": f"{year:04d}-{month:02d}-{day:02d}",
        "amount": f"{rng.randint(200, 90000):,}.00",
        "hospitalName": f"{rng.choice(_HOSP_PREFIX)} {rng.choice(_HOSP_SUFFIX)}",
        "diagnosisText": " ".join(words),
        "checkbox": checkbox,
        "remarks": remarks,
    }


def doc_id(index: int) -> str:
    return f"DOC-{index + 1:03d}"


# --------------------------------------------------------------------------- value noise

def _fullwidth(text: str) -> str:
    return "".join(chr(ord(ch) + 0xFEE0) if "!" <= ch <= "~" else ch for ch in text)


def corrupt(value: str, field_name: str, rng: random.Random) -> str:
    """Return a WRONG version of a non-empty value (never equal to it, even after normalising)."""
    if field_name == "checkbox":
        return "N" if value == "Y" else "Y"
    words = value.split()
    if field_name == "diagnosisText" and len(words) >= 3 and rng.random() < 0.30:
        words.pop(rng.randrange(len(words)))
        return " ".join(words)
    positions = [i for i, ch in enumerate(value) if ch.isalnum()]
    i = rng.choice(positions)
    ch = value[i]
    if ch.isdigit():
        new = _DIGIT_CONFUSION[ch]
    else:
        new = _LETTER_CONFUSION[ch.lower()]
        new = new.upper() if ch.isupper() else new
    return value[:i] + new + value[i + 1:]


def _canon_variant(field_name: str, value: str, rng: random.Random) -> str:
    if not value:
        return value
    if field_name == "claimantName":
        return value.replace(" ", "")
    if field_name == "claimDate":
        y, m, d = value.split("-")
        return rng.choice([f"{y}/{m}/{d}", f"{y}.{int(m)}.{int(d)}", f"{y}年{int(m)}月{int(d)}日"])
    if field_name in ("policyNo", "amount"):
        return _fullwidth(value)
    return value + " "


def _soft_variant(field_name: str, value: str, rng: random.Random) -> str:
    if not value:
        return value
    if field_name == "policyNo":
        return rng.choice([value.lower(), value.replace("-", "")])
    if field_name in ("claimantName", "hospitalName", "checkbox"):
        return value.lower()
    if field_name == "amount":
        return value.replace(",", "")
    if field_name == "diagnosisText":
        return value[0].upper() + value[1:] if rng.random() < 0.5 else value.replace("-", " ")
    if field_name == "remarks":
        return value[0].upper() + value[1:]
    return value


def _gap_variant(field_name: str, value: str, rng: random.Random) -> str:
    if not value:
        return value
    if field_name == "policyNo":
        return value.replace("-", "_")
    if field_name == "claimantName":
        first, _, rest = value.partition(" ")
        return f"{first[0]}. {rest}"
    if field_name == "claimDate":
        y, m, d = value.split("-")
        return f"{d} {_MONTHS[int(m) - 1]} {y}"
    if field_name == "amount":
        return "$" + value
    if field_name == "hospitalName":
        if "'" in value:
            return value.replace("'", "")
        if "&" in value:
            return value.replace("&", "and")
        head, _, last = value.rpartition(" ")
        return f"{head} {last[:4]}."
    if field_name == "diagnosisText":
        words = value.split()
        if len(words) >= 2:
            i = rng.randrange(len(words) - 1)
            words[i], words[i + 1] = words[i + 1], words[i]
        return " ".join(words)
    if field_name == "checkbox":
        return {"Y": "Yes", "N": "No"}.get(value, value)
    return "Note: " + value


def _slip(value: str) -> str:
    """Misplace the decimal: ``1,250.00`` becomes ``125,000`` (a 100 times larger amount)."""
    digits = value.replace(",", "").replace(".", "")
    return f"{int(digits):,}"


# --------------------------------------------------------------------------- readers

def _draws(seed: int, doc: str, field_name: str, reader: str) -> tuple[list[float], random.Random]:
    """Seven fixed-order uniform draws plus a separate stream for content choices."""
    base = f"read|{seed}|{doc}|{field_name}|{reader}"
    rng = random.Random(base)
    return [rng.random() for _ in range(7)], random.Random(base + "|content")


def read_cell(model: ReaderModel, reader: str, seed: int, doc: str, field_name: str, truth: str) -> str:
    """One reading of one cell (before structural failures such as truncation)."""
    u, content = _draws(seed, doc, field_name, reader)
    u_err, u_slip, u_gap, u_soft, u_canon, u_fill, _ = u
    if truth == "":
        return _BLANK_DEFAULTS.get(field_name, "") if u_fill < model.blank_fill[field_name] else ""
    if u_err < model.err[field_name]:
        return corrupt(truth, field_name, content)
    if field_name == "amount" and u_slip < model.slip[field_name]:
        return _slip(truth)
    if u_gap < model.gap[field_name]:
        return _gap_variant(field_name, truth, content)
    if u_soft < model.soft[field_name]:
        return _soft_variant(field_name, truth, content)
    if u_canon < model.canon[field_name]:
        return _canon_variant(field_name, truth, content)
    return truth


def generate_cells(
    scenario: Scenario | str,
    seed: int = DEFAULT_SEED,
    n_docs: int = DEFAULT_DOCS,
    data_seed: int = DATA_SEED,
) -> list[Cell]:
    """Generate every cell of a scenario for one noise seed (one repeat)."""
    scenario = get_scenario(scenario) if isinstance(scenario, str) else scenario
    cells: list[Cell] = []
    for index in range(n_docs):
        doc, layout, truth = doc_id(index), layout_for(index), make_truth(index, data_seed)
        validator_cut = _validator_cut(scenario, seed, doc)
        for position, name in enumerate(FIELDS):
            value = truth[name]
            primary = read_cell(scenario.primary, "primary", seed, doc, name, value)
            validator = read_cell(scenario.validator, "validator", seed, doc, name, value)
            shared_rate = scenario.shared_error.get(name, 0.0)
            if value and shared_rate:
                u_shared = random.Random(f"shared|{seed}|{doc}|{name}")
                if u_shared.random() < shared_rate:
                    primary = validator = corrupt(value, name, u_shared)
            miss = scenario.region_miss.get(layout, {}).get(name, 0.0)
            if miss and _draws(seed, doc, name, "primary")[0][6] < miss:
                primary = ""
            if position >= validator_cut:
                validator = ""
            cells.append(Cell(doc, layout, name, primary, validator, value))
    return cells


def _validator_cut(scenario: Scenario, seed: int, doc: str) -> int:
    """Index of the first field the validator did NOT return (``len(FIELDS)`` means no cut)."""
    if not scenario.truncate_doc:
        return len(FIELDS)
    rng = random.Random(f"truncate|{seed}|{doc}")
    u_cut, u_missing, u_where = rng.random(), rng.random(), rng.random()
    if u_cut >= scenario.truncate_doc:
        return len(FIELDS)
    if u_missing < scenario.truncate_missing:
        return 0
    return 1 + int(u_where * (len(FIELDS) - 1))


# --------------------------------------------------------------------------- comparator pairs

COMPARE_PAIRS: tuple[tuple[str, str, str, str], ...] = (
    # (label, field, primary, validator)
    ("both empty", "remarks", "", ""),
    ("identical", "policyNo", "ZX-100", "ZX-100"),
    ("date separators", "claimDate", "2026/01/15", "2026-01-15"),
    ("full-width digits", "amount", "１,２００.００", "1,200.00"),
    ("name spacing (name field)", "claimantName", "Orla Pemberton", "OrlaPemberton"),
    ("same spacing, other field", "hospitalName", "Test Wing", "TestWing"),
    ("case only", "hospitalName", "ABC Clinic", "abc clinic"),
    ("separators only", "policyNo", "ZX-100", "ZX100"),
    ("misplaced decimal", "amount", "1,200.00", "120,000"),
    ("one character in a long value", "diagnosisText", "AAAAAABBBBBB", "AAAAAABBBBBC"),
    ("short numbers", "amount", "10", "100"),
    ("currency sign", "amount", "$1,200.00", "1,200.00"),
    ("value vs empty", "remarks", "urgent", ""),
    ("empty vs value", "remarks", "", "urgent"),
    ("blank box, default filled", "checkbox", "", "N"),
)
