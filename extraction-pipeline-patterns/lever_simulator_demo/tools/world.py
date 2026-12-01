"""The synthetic world: documents, layouts and the noisy readers.

Everything is invented. 40 documents in three layout variants, 8 scored fields and
one constant meta field (``formTitle``, used only by trap 3). Two readers are
simulated: a whole-page reader (Lane A, also the validator) and a crop reader
(Lane B). Their error profiles are invented, per field, per lane and per layout.

Determinism: every cell of every reading draws from its own stream, seeded by
(noise seed, document, lane, field) and always consumes the same four draws, so
changing a rate moves a cell only where the rate crosses its fixed draw.
"""

from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass
from typing import Any, Mapping

from common import IDEOGRAPHIC_SPACE as IS

FIELDS = ("holderName", "birthDate", "tickMark", "amount", "diagnoses",
          "witnessName", "admissionDays", "remarks")
META_FIELDS = ("formTitle",)
SCAFFOLD_FIELDS = ("birthDateRaw",)  # extraction scaffolding, never scored

FIELD_KIND = {
    "holderName": "name with an ideographic space",
    "birthDate": "date printed with an era (ISO expected)",
    "tickMark": "checkbox (Yes / No)",
    "amount": "amount, digits only expected",
    "diagnoses": "list field ('a / b / c' expected)",
    "witnessName": "handwriting-like, noisy",
    "admissionDays": "table region on layouts A and B only",
    "remarks": "blank expected on most documents",
}

DATA_SEED = 7
LAYOUT_COUNTS = (("A", 22), ("B", 12), ("C", 6))
LAYOUTS = tuple(name for name, _ in LAYOUT_COUNTS)
TITLE = "Medical Claim Form"
TITLE_TYPO = "Medical Claim Fom"

# Vertical position (fraction of page height) of each field's row, per layout.
# A field missing from a layout is not printed there (ground truth blank).
_ROWS_A = {"holderName": (0.06, 0.10), "birthDate": (0.12, 0.16), "tickMark": (0.28, 0.32),
           "amount": (0.36, 0.40), "diagnoses": (0.42, 0.50), "admissionDays": (0.58, 0.66),
           "witnessName": (0.78, 0.84), "remarks": (0.88, 0.94)}
ROWS: dict[str, dict[str, tuple[float, float]]] = {
    "A": _ROWS_A,
    "B": {**_ROWS_A, "admissionDays": (0.44, 0.52), "diagnoses": (0.56, 0.64)},
    "C": {k: v for k, v in _ROWS_A.items() if k not in ("admissionDays", "witnessName")},
}

# Invented per-field, per-reader error profiles.
#   fmt   : chance the right value arrives in the reader's own wrong FORMAT (a rule can fix it)
#   wrong : chance of a misread (a rule cannot fix it)
#   empty : chance of reading nothing
#   slip  : (birthDate) chance the reader's own era-to-year arithmetic is off by one year
#   hard  : misread chance on a document flagged hard for this field
RATES_A: dict[str, dict[str, float]] = {
    "holderName": dict(fmt=0.60, wrong=0.03, empty=0.01),
    "birthDate": dict(fmt=0.30, wrong=0.06, empty=0.01, slip=0.20),
    "tickMark": dict(fmt=0.50, wrong=0.0, empty=0.25),
    "amount": dict(fmt=0.55, wrong=0.05, empty=0.01),
    "diagnoses": dict(fmt=0.55, wrong=0.05, empty=0.02),
    "witnessName": dict(fmt=0.20, wrong=0.35, empty=0.03, hard=0.90),
    "admissionDays": dict(fmt=0.30, wrong=0.06, empty=0.02),
    "remarks": dict(fmt=0.0, wrong=0.05, empty=0.05),
    "formTitle": dict(fmt=0.03, wrong=0.0, empty=0.0),
}
FILL_A = {"remarks": 0.35, "admissionDays": 0.15, "witnessName": 0.15}

_B_OVERRIDES: dict[str, dict[str, float]] = {
    "tickMark": dict(fmt=0.50, wrong=0.0, empty=0.03),
    "admissionDays": dict(fmt=0.30, wrong=0.03, empty=0.01),
    "witnessName": dict(fmt=0.20, wrong=0.15, empty=0.02, hard=0.90),
}
RATES_B: dict[str, dict[str, float]] = {
    name: _B_OVERRIDES.get(name, {**prof, "wrong": prof["wrong"] * 0.6, "empty": prof["empty"] * 0.5})
    for name, prof in RATES_A.items()
}
FILL_B_DEFAULT = 0.02

LAYOUT_WRONG_MULT = {"A": 1.0, "B": 1.2, "C": 1.5}
DISTRACTOR_HEIGHT = 0.28   # a crop taller than this includes neighbouring rows
DISTRACTOR_WRONG = 0.15    # extra misread chance when it does

_SURNAMES = ("Aoki", "Baba", "Chiba", "Daito", "Endo", "Fujii", "Goto", "Hara", "Ito", "Jinno", "Kato", "Maeda")
_GIVEN = ("Mina", "Haru", "Ren", "Sora", "Yui", "Kaito", "Riko", "Taro")
_TERMS = ("hypertension", "diabetes", "asthma", "arthritis", "migraine", "anemia")
ABBREVIATIONS = {"hypertension": "HTN", "diabetes": "DM"}
_REMARKS = ("see attached note", "follow up in two weeks", "referred to clinic")
_LOOKALIKE = {"a": "o", "o": "a", "u": "v", "v": "u", "l": "I", "i": "l", "n": "m", "m": "n",
              "e": "c", "c": "e", "r": "n", "h": "b", "k": "h", "t": "f", "s": "5", "g": "q"}


@dataclass(frozen=True)
class Doc:
    """One synthetic document. ``truth`` is what the form says; ``gt`` is the ground truth file."""

    doc_id: str
    layout: str
    truth: Mapping[str, str | None]
    gt: Mapping[str, str | None]
    hard: tuple[str, ...] = ()


def stable_hash(*parts: Any) -> int:
    """Platform-independent integer hash of the parts (sha256, first 8 hex digits)."""
    return int(hashlib.sha256("|".join(str(p) for p in parts).encode("utf-8")).hexdigest()[:8], 16)


def generate_docs(n: int = 40, gt_typo: bool = False) -> list[Doc]:
    """The fixed synthetic documents (seed 7). ``n`` documents keep the 22/12/6 layout mix scaled down.

    ``gt_typo`` plants a typo in the ground-truth ``formTitle`` of every document (trap 3).
    """
    rng = random.Random(f"world|{DATA_SEED}")
    layouts = [name for name, count in LAYOUT_COUNTS for _ in range(count)]
    rng.shuffle(layouts)
    layouts = layouts[:n] if n <= len(layouts) else layouts
    docs: list[Doc] = []
    for i, layout in enumerate(layouts, 1):
        surname, given = rng.choice(_SURNAMES), rng.choice(_GIVEN)
        wit_s, wit_g = rng.choice(_SURNAMES), rng.choice(_GIVEN)
        year, month, day = rng.randint(1940, 2021), rng.randint(1, 12), rng.randint(1, 28)
        ticked = rng.random() < 0.45
        amount = rng.randrange(8, 980) * 100
        k = rng.randint(1, 3)
        terms = rng.sample(_TERMS, k)
        days = rng.randint(2, 21)
        has_remark = rng.random() < 0.15
        remark = rng.choice(_REMARKS)
        truth: dict[str, str | None] = {
            "holderName": f"{surname}{IS}{given}",
            "birthDate": f"{year:04d}-{month:02d}-{day:02d}",
            "tickMark": "Yes" if ticked else "No",
            "amount": str(amount),
            "diagnoses": " / ".join(terms),
            "witnessName": f"{wit_s} {wit_g}",
            "admissionDays": str(days),
            "remarks": remark if has_remark else None,
            "formTitle": TITLE,
        }
        for name in FIELDS:
            if name not in ROWS[layout]:
                truth[name] = None
        gt = dict(truth)
        if gt_typo:
            gt["formTitle"] = TITLE_TYPO
        docs.append(Doc(f"D{i:03d}", layout, truth, gt))
    return docs


def reported_doc_id(docs: list[Doc]) -> str:
    """The 'reported' document: the first layout-A document from D005 on (flagged hard for witnessName)."""
    for doc in docs:
        if doc.layout == "A" and doc.doc_id >= "D005" and doc.truth["witnessName"]:
            return doc.doc_id
    raise ValueError("no layout A document found")


def with_reported(docs: list[Doc]) -> list[Doc]:
    """Copy of the documents with the reported one flagged hard for ``witnessName``."""
    rid = reported_doc_id(docs)
    return [Doc(d.doc_id, d.layout, d.truth, d.gt, ("witnessName",) if d.doc_id == rid else d.hard) for d in docs]


# ----------------------------------------------------------------------------- value helpers

def substitute(text: str, u: float) -> str:
    """Replace one alphanumeric character by a look-alike (always changes the text)."""
    idx = [i for i, ch in enumerate(text) if ch.isalnum()]
    if not idx:
        return text
    i = idx[int(u * len(idx)) % len(idx)]
    ch = text[i]
    if ch.isdigit():
        new = str((int(ch) + 1) % 10)
    else:
        new = _LOOKALIKE.get(ch.lower(), "x" if ch.lower() != "x" else "y")
        new = new.upper() if ch.isupper() else new
    return text[:i] + new + text[i + 1:]


def era_text(iso: str, spread: float, u: float) -> str:
    """ISO date to era text: R (base 2018), H (1988), S (1925). Era boundaries inside a year are ignored."""
    y, m, d = (int(p) for p in iso.split("-"))
    if y >= 2019:
        era, n = "R", y - 2018
    elif y >= 1989:
        era, n = "H", y - 1988
    else:
        era, n = "S", y - 1925
    n_txt = "\u5143" if n == 1 else str(n)
    plain = f"{era}{n_txt}\u5e74{m}\u6708{d}\u65e5"
    if spread < 0:
        return plain
    if u < 0.5:
        return f"{era} {n_txt} \u5e74 {m} \u6708 {d} \u65e5"
    return "".join(chr(ord(c) + 0xFEE0) if c.isascii() and c.isalnum() else c for c in plain)


def _perceive(field: str, truth: str, u3: float, u4: float) -> str:
    """The misread version of a true value (what a wrong read looks like)."""
    if field == "holderName":
        surname, given = truth.split(IS, 1)
        return surname + IS + substitute(given, u3)
    if field == "witnessName":
        return truth[:-1] if u4 < 0.4 else substitute(truth, u3)
    if field == "diagnoses":
        items = truth.split(" / ")
        return " / ".join(items[:-1]) if len(items) > 1 else substitute(truth, u3)
    if field == "remarks":
        words = truth.split(" ")
        return " ".join(words[:-1]) if len(words) > 1 else truth[:-1]
    return substitute(truth, u3)


def _variant(field: str, perceived: str, u3: float) -> str:
    """The reader's own wrong FORMAT of a value (the characters are right)."""
    if field == "holderName":
        surname, given = perceived.split(IS, 1)
        return f"{surname}  {given}" if u3 < 0.15 else f"{surname} {given}"
    if field == "witnessName":
        return perceived.replace(" ", "  ", 1) if u3 < 0.5 else perceived + " "
    if field == "amount":
        grouped = f"{int(perceived):,}" if perceived.isdigit() else perceived
        if u3 < 0.4:
            return grouped
        if u3 < 0.7:
            return "".join(chr(ord(c) + 0xFEE0) if c.isdigit() else c for c in perceived)
        return "JPY " + grouped
    if field == "diagnoses":
        items = perceived.split(" / ")
        abbreviated = [ABBREVIATIONS.get(t, t) for t in items]
        if u3 < 0.45 or (0.45 <= u3 < 0.85 and abbreviated == items):
            return "/".join(items)
        if u3 < 0.85:
            return " / ".join(abbreviated)
        return ", ".join(items)
    if field == "admissionDays":
        return f"{perceived} days"
    if field == "formTitle":
        return perceived + "."
    return perceived


def _junk(field: str, u2: float, u3: float) -> str:
    """What a reader writes where the form has nothing (filler or a hallucination)."""
    if field == "remarks":
        return ("N/A", "none", "-")[int(u3 * 3) % 3] if u2 < 0.85 else "see attached note"
    if field == "admissionDays":
        return str(2 + int(u3 * 19))
    if field == "witnessName":
        return ("Sato Ren", "Mori Aya", "Ono Kei")[int(u3 * 3) % 3]
    return "x"


def clip_value(value: str) -> str:
    """A value cut by a crop edge: the last character is lost."""
    return value[:-1]


def draws(seed: int, doc_id: str, lane: str, field: str) -> tuple[float, float, float, float]:
    """The four fixed draws of one cell of one reading."""
    rng = random.Random(f"{seed}|{doc_id}|{lane}|{field}")
    return rng.random(), rng.random(), rng.random(), rng.random()


# ----------------------------------------------------------------------------- the readers

def read_field(doc: Doc, field: str, lane: str, seed: int, rates: Mapping[str, float], fill: float, *,
               present: bool = True, scale: float = 1.0, hint_strength: float = 0.0,
               wrong_extra: float = 0.0, specific_doc: str | None = None,
               force_wrong: bool = False, clipped: bool = False) -> dict[str, str | None]:
    """One noisy reading of one field. Returns the output keys (``birthDate`` also yields its raw era text).

    ``scale`` multiplies misread and empty chances (a stronger model uses < 1); ``hint_strength`` removes
    that share of misreads; ``specific_doc`` names a document for which a document-specific hint makes the
    misread chance almost zero; ``force_wrong`` is a deterministic misread (contagion or collateral damage);
    ``clipped`` is a crop that cut the row (the value is wrong but not empty).
    """
    u1, u2, u3, u4 = draws(seed, doc.doc_id, lane, field)
    truth = doc.truth[field] if present else None
    if truth is None:
        if force_wrong:
            return {field: _junk(field, 0.9, 0.5)}
        if u1 < fill:
            return {field: _junk(field, u2, u3)}
        return {field: None}
    wrong = rates.get("hard", rates["wrong"]) if field in doc.hard else rates["wrong"] * LAYOUT_WRONG_MULT[doc.layout]
    wrong = min(0.95, wrong * scale + wrong_extra) * (1.0 - hint_strength)
    if specific_doc is not None and doc.doc_id == specific_doc:
        wrong = 0.02
    empty = rates["empty"] * scale
    if force_wrong:
        u1, u3, u4 = empty + 0.0001, 0.37, 0.61  # lands in the misread band, fixed details
        wrong = max(wrong, 0.5)
    if clipped:
        return {field: clip_value(truth)}

    if field == "tickMark":
        if force_wrong:
            return {field: None if truth == "Yes" else "Yes"}
        if truth == "Yes":
            if u1 < empty:
                return {field: None}
            return {field: ("Y", "true", "yes")[int(u3 * 3) % 3] if u2 < rates["fmt"] else "Yes"}
        return {field: None if u2 < 0.6 else ("no", "N", "No")[int(u3 * 3) % 3]}
    if field == "birthDate":
        if u1 < empty:
            return {"birthDateRaw": None, "birthDate": None}
        y, m, d = (int(p) for p in truth.split("-"))
        if u1 < empty + wrong:
            d = d % 28 + 1
        perceived = f"{y:04d}-{m:02d}-{d:02d}"
        model_year = y + 1 if u4 < rates["slip"] else y
        spread = u2 if u2 < rates["fmt"] else -1.0
        return {"birthDateRaw": era_text(perceived, spread, u3),
                "birthDate": f"{model_year:04d}-{m:02d}-{d:02d}"}
    if u1 < empty:
        return {field: None}
    perceived = _perceive(field, truth, u3, u4) if u1 < empty + wrong else truth
    return {field: _variant(field, perceived, u3) if u2 < rates["fmt"] else perceived}


def read_page(doc: Doc, lane: str, seed: int, *, scale: float = 1.0,
              strengths: Mapping[str, float] | None = None, specific: Mapping[str, str] | None = None,
              forced: frozenset[tuple[str, str]] = frozenset()) -> dict[str, str | None]:
    """A whole-page reading (Lane A or validator): every field plus meta and scaffold keys."""
    strengths, specific = strengths or {}, specific or {}
    out: dict[str, str | None] = {}
    for field in (*FIELDS, *META_FIELDS):
        out.update(read_field(
            doc, field, lane, seed, RATES_A[field], FILL_A.get(field, 0.0),
            present=field in ROWS[doc.layout] or field in META_FIELDS,
            scale=scale, hint_strength=strengths.get(field, 0.0), specific_doc=specific.get(field),
            force_wrong=(doc.doc_id, field) in forced))
    return out


def crop_overlap(layout: str, field: str, top: float, bottom: float) -> float | None:
    """Share of the field's row inside the crop (None when the layout has no such row)."""
    row = ROWS[layout].get(field)
    if row is None:
        return None
    y0, y1 = row
    inside = max(0.0, min(bottom, y1) - max(top, y0))
    return round(inside / (y1 - y0), 6)


def read_crop(doc: Doc, lane: str, seed: int, fields: tuple[str, ...], top: float, bottom: float, margin: float, *,
              scale: float = 1.0, strengths: Mapping[str, float] | None = None,
              specific: Mapping[str, str] | None = None,
              forced: frozenset[tuple[str, str]] = frozenset()) -> dict[str, str | None]:
    """A crop reading (Lane B): geometry decides empty (row outside), clipped (row cut) or a normal read."""
    strengths, specific = strengths or {}, specific or {}
    eff_top, eff_bottom = max(0.0, round(top - margin, 6)), min(1.0, round(bottom + margin, 6))
    height = round(eff_bottom - eff_top, 6)
    out: dict[str, str | None] = {}
    for field in fields:
        share = crop_overlap(doc.layout, field, eff_top, eff_bottom)
        if share is not None and share <= 0.0:
            out.update(_empty_outputs(field))
            continue
        extra = DISTRACTOR_WRONG if height > DISTRACTOR_HEIGHT else 0.0
        out.update(read_field(
            doc, field, lane, seed, RATES_B[field], FILL_B_DEFAULT, present=share is not None, scale=scale,
            hint_strength=strengths.get(field, 0.0), wrong_extra=extra, specific_doc=specific.get(field),
            force_wrong=(doc.doc_id, field) in forced,
            clipped=share is not None and share < 1.0))
    return out


def _empty_outputs(field: str) -> dict[str, str | None]:
    return {"birthDateRaw": None, "birthDate": None} if field == "birthDate" else {field: None}


def crop_height(top: float, bottom: float, margin: float) -> float:
    """Height of a crop after the margin (clamped to the page)."""
    return round(min(1.0, bottom + margin) - max(0.0, top - margin), 6)
