"""Shared helpers: hashing, ground-truth CSV I/O, value comparison, JSON.

Python standard library only. No network access. SIMULATION: every value in this demo is synthetic.

Mirrors (read from the real code, simplified): the canonical comparison of
ocr_eval_mlflow/confidence/scorer.py (canonicalize, compare_value, evaluate_ground_truth) and the
ground-truth CSV rules of ocr_eval_mlflow/datasets/lineage.py (two header rows, UTF-8 with BOM,
the parent's line ending is kept). check_parity.py compares the comparison functions with the real ones.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import unicodedata
from pathlib import Path
from typing import Any, Iterable

DEMO_ROOT = Path(__file__).resolve().parents[1]

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_USAGE = 2
EXIT_UNDECIDED = 3

BOM = b"\xef\xbb\xbf"
GT_REL = Path("ground_truth") / "ground_truth.csv"
SCOPE_REL = Path("ground_truth") / "ground_truth_scope.json"
SOURCES_REL = Path("ground_truth") / "sources"

SIMULATION_NOTE = "SIMULATION: every value here is synthetic and invented; nothing is real data."
SIMULATION_TAG = "SIMULATION: synthetic data, nothing real"


class DemoError(Exception):
    """A rule was violated or the data is unusable (exit code 1 for the ledger, 2 for the gate)."""


def banner() -> None:
    print(SIMULATION_NOTE)


# ---------------------------------------------------------------- hashing


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(Path(path).read_bytes())


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(value: Any) -> str:
    """Short, stable identity of any JSON-able value (used for the comparability context)."""
    return sha256_bytes(canonical_json(value).encode("utf-8"))[:16]


# ---------------------------------------------------------------- ground-truth CSV


def read_gt_text(path: Path) -> tuple[list[list[str]], str]:
    """Two-row-header CSV: row 0 = labels, row 1 = field keys, rows 2+ = documents. Also returns the line ending."""
    text = Path(path).read_bytes().decode("utf-8-sig")
    eol = "\r\n" if "\r\n" in text else "\n"
    rows = list(csv.reader(io.StringIO(text)))
    if len(rows) < 2 or "FileName" not in rows[1]:
        raise DemoError(f"{Path(path).name}: ground truth needs two header rows and a FileName column")
    return rows, eol


def read_gt(path: Path) -> list[list[str]]:
    return read_gt_text(path)[0]


def render_gt(rows: list[list[str]], eol: str = "\n") -> bytes:
    """Always UTF-8 with BOM; the line ending of the parent is kept (as the real ledger does)."""
    buf = io.StringIO()
    csv.writer(buf, lineterminator=eol).writerows(rows)
    return BOM + buf.getvalue().encode("utf-8")


def gt_cells(rows: list[list[str]]) -> dict[tuple[str, str], str]:
    """(document, field) -> ground-truth value ('' means expected blank)."""
    keys = rows[1]
    name_idx = keys.index("FileName")
    cells: dict[tuple[str, str], str] = {}
    for row in rows[2:]:
        for idx, key in enumerate(keys):
            if idx != name_idx:
                cells[(row[name_idx], key)] = row[idx] if idx < len(row) else ""
    return cells


# ---------------------------------------------------------------- comparison (mirrors the real scorer)

_DATE_RE = re.compile(r"(?<!\d)(\d{4})\s*[/\.\-年]\s*(\d{1,2})\s*[/\.\-月]\s*(\d{1,2})\s*日?(?!\d)")


def _text(value: Any) -> str:
    return "" if value is None else str(value)


def _normalise_date(match: re.Match[str]) -> str:
    return f"{int(match.group(1)):04d}-{int(match.group(2)):02d}-{int(match.group(3)):02d}"


def canonicalize(
    value: Any,
    field_name: str = "",
    *,
    canonical_name_fields: Iterable[str] = (),
    canonical_middledot_fields: Iterable[str] = (),
) -> str:
    """Symmetric, field-aware canonical form: NFKC and strip, optional middle dots, dates, name spaces."""
    text = unicodedata.normalize("NFKC", _text(value)).strip()
    if field_name in set(canonical_middledot_fields):
        text = re.sub(r"[·・･]", "・", text)
    text = _DATE_RE.sub(_normalise_date, text)
    if field_name in set(canonical_name_fields):
        text = re.sub(r"\s+", "", text)
    return text


def compare_value(
    field_name: str,
    predicted: Any,
    truth: Any,
    *,
    canonical_name_fields: Iterable[str] = (),
    canonical_middledot_fields: Iterable[str] = (),
) -> dict[str, Any]:
    """Two tiers, as the real scorer: 'exact', else 'canonical' when the canonical forms are equal, else 'none'.

    ``canonical_match`` is True for exact AND canonical: it is the correctness the experiment scorer counts.
    (The deployed service comparator has one more tier, 'normalised'; this demo does not model it.)
    """
    exact = predicted == truth
    if exact:
        match_type = "exact"
    else:
        same = canonicalize(predicted, field_name, canonical_name_fields=canonical_name_fields,
                            canonical_middledot_fields=canonical_middledot_fields) == canonicalize(
            truth, field_name, canonical_name_fields=canonical_name_fields,
            canonical_middledot_fields=canonical_middledot_fields)
        match_type = "canonical" if same else "none"
    return {"field_name": field_name, "exact_match": exact,
            "canonical_match": match_type in {"exact", "canonical"}, "match_type": match_type}


def evaluate_ground_truth(predicted: dict[str, Any], truth: dict[str, Any], **kwargs: Any) -> dict[str, int]:
    """Exact and canonical counts for one document (every ground-truth field counts)."""
    exact = canonical = 0
    for name in truth:
        result = compare_value(name, predicted.get(name), truth.get(name), **kwargs)
        exact += result["exact_match"]
        canonical += result["canonical_match"]
    return {"fields_evaluated": len(truth), "exact_correct": exact, "canonical_correct": canonical}


# ---------------------------------------------------------------- JSON


def load_json(path: Path, default: Any = None) -> Any:
    path = Path(path)
    if not path.is_file():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise DemoError(f"{path.name}: invalid JSON ({exc.msg})") from exc


def save_json(path: Path, data: Any) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def ratio(num: float, den: float) -> float:
    return num / den if den else 0.0
