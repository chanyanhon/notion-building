"""Field comparator: turns two readings of one field into HIGH or LOW.

Two modes, because the repository has two comparators (page 3 of the series):

* ``service``    - the deployed comparator. Order: both empty, exact, canonical,
                   normalised -> HIGH; fuzzy and none -> LOW.
* ``experiment`` - the experiment-side scorer. Order: exact, canonical -> HIGH;
                   everything else -> LOW (match type ``none``; no fuzzy score).

Rules kept from the real code (written again here, small and on purpose):

* A missing value and an empty value are the same reading.
* canonical  = NFKC, dates written ``YYYY/M/D``, ``YYYY.M.D``, ``YYYY-M-D`` or with
               the kanji markers become ``YYYY-MM-DD``, internal whitespace removed
               for the listed name fields, then trimmed.
* normalised = NFKC, lower case, all whitespace removed, a fixed punctuation list
               removed (period, comma, hyphen, slash, parentheses and the
               Japanese brackets and marks). Apostrophe, ampersand and currency
               signs are NOT removed.
* fuzzy      = similarity of the normalised texts at or above 85 (out of 100).
               Fuzzy never makes a value HIGH. It only labels a LOW as a near miss.

Deliberate omissions (not needed by the synthetic fields): the service also folds
hiragana into katakana for reading fields, unifies middle dots, normalises time of
day and expands two-digit years (that last rule depends on today's date, which
would make the demo non-deterministic).

The similarity is a tiny token-sort ratio built on ``difflib`` (the service uses
rapidfuzz). Scores can differ from rapidfuzz in rare cases; the tier decision
does not depend on that, because fuzzy is LOW either way.
"""

from __future__ import annotations

import difflib
import re
import unicodedata
from dataclasses import dataclass
from typing import Any

SERVICE = "service"
EXPERIMENT = "experiment"
MODES = (SERVICE, EXPERIMENT)

HIGH = "HIGH"
LOW = "LOW"

FUZZY_THRESHOLD = 85

# Fields whose internal whitespace carries no meaning (the service keeps a short, fixed list).
NAME_FIELDS = frozenset({"claimantName"})

# Match types that make a value HIGH, per mode.
HIGH_MATCH_TYPES = {
    SERVICE: frozenset({"exact", "canonical", "normalized"}),
    EXPERIMENT: frozenset({"exact", "canonical"}),
}

_DATE_RE = re.compile(r"(?<!\d)(\d{4})\s*[/.\-年]\s*(\d{1,2})\s*[/.\-月]\s*(\d{1,2})\s*日?(?!\d)")
_PUNCTUATION_RE = re.compile(r"[.,\-/()（）【】「」『』、。・]")


@dataclass(frozen=True)
class Comparison:
    """Result of comparing two readings of one field."""

    field: str
    match_type: str            # exact | canonical | normalized | fuzzy | none
    confidence: str            # HIGH | LOW
    fuzzy_score: float | None  # None in experiment mode (that scorer has no fuzzy step)
    rule: str                  # short sentence naming the rule that decided


def to_text(value: Any) -> str:
    """Missing (None) and empty are the same reading: both become the empty string."""
    return "" if value is None else str(value)


def _iso_date(match: re.Match[str]) -> str:
    return f"{int(match.group(1)):04d}-{int(match.group(2)):02d}-{int(match.group(3)):02d}"


def canonicalize(value: Any, field: str = "") -> str:
    """Symmetric canonical form (the same rules for both sides)."""
    text = unicodedata.normalize("NFKC", to_text(value))
    text = _DATE_RE.sub(_iso_date, text)
    if field in NAME_FIELDS:
        text = re.sub(r"\s+", "", text)
    return text.strip()


def normalise(value: Any) -> str:
    """Aggressive form: NFKC, lower case, no whitespace, listed punctuation removed."""
    text = unicodedata.normalize("NFKC", to_text(value)).lower().strip()
    text = re.sub(r"\s+", "", text)
    return _PUNCTUATION_RE.sub("", text).strip()


def token_sort_ratio(left: str, right: str) -> float:
    """Token-sort similarity, 0 to 100: sort the whitespace tokens, then compare.

    Uses the difflib matching-block ratio, 2 * matches / total length, with the
    junk heuristic switched off so that the result is stable for short strings.
    """
    a = " ".join(sorted(left.split()))
    b = " ".join(sorted(right.split()))
    if not a or not b:
        return 0.0
    return 100.0 * difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()


def compare_field(
    field: str,
    primary: Any,
    validator: Any,
    mode: str = SERVICE,
    fuzzy_threshold: float = FUZZY_THRESHOLD,
) -> Comparison:
    """Compare the primary reading with the validator reading of one field."""
    if mode not in MODES:
        raise ValueError(f"unknown comparator mode {mode!r}; choose one of {MODES}")
    if mode == EXPERIMENT:
        return _compare_experiment(field, primary, validator)
    return _compare_service(field, to_text(primary), to_text(validator), fuzzy_threshold)


def _result(field: str, match_type: str, mode: str, score: float | None, rule: str) -> Comparison:
    confidence = HIGH if match_type in HIGH_MATCH_TYPES[mode] else LOW
    return Comparison(field, match_type, confidence, score, rule)


def _compare_service(field: str, a: str, b: str, threshold: float) -> Comparison:
    if not a and not b:
        return _result(field, "exact", SERVICE, 100.0, "both readings empty: agree there is no value")
    if a == b:
        return _result(field, "exact", SERVICE, 100.0, "identical text")
    if canonicalize(a, field) == canonicalize(b, field):
        return _result(field, "canonical", SERVICE, 100.0, "equal after canonical rules")
    na, nb = normalise(a), normalise(b)
    if na == nb:
        return _result(field, "normalized", SERVICE, 100.0, "equal after normalised rules")
    score = round(token_sort_ratio(na, nb), 1)
    if score >= threshold:
        return _result(field, "fuzzy", SERVICE, score, "near miss: fuzzy never makes HIGH")
    return _result(field, "none", SERVICE, score, "no rule matched")


def _compare_experiment(field: str, primary: Any, validator: Any) -> Comparison:
    if primary == validator:
        return _result(field, "exact", EXPERIMENT, None, "identical value")
    if canonicalize(primary, field) == canonicalize(validator, field):
        return _result(field, "canonical", EXPERIMENT, None, "equal after canonical rules")
    return _result(field, "none", EXPERIMENT, None, "no exact or canonical match: only these make HIGH here")


def score_against_truth(field: str, predicted: Any, truth: Any) -> tuple[bool, bool]:
    """Return ``(exact_match, canonical_match)`` of a prediction against ground truth.

    Mirrors the evaluation policy: correctness is exact or canonical equality.
    The normalised tier is NOT used for correctness, even when the service
    comparator uses it for HIGH. That asymmetry is what creates some escaped
    HIGH-wrong values in service mode.
    """
    exact = to_text(predicted) == to_text(truth)
    canonical = exact or canonicalize(predicted, field) == canonicalize(truth, field)
    return exact, canonical
