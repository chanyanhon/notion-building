"""Offline pairing simulation: predict the LOW rate and escaped HIGH-wrong from saved outputs (SIMULATION).

Rung two of the ladder. Take SAVED primary outputs and SAVED validator-only outputs of the same documents, pair
them cell by cell and recompute HIGH and LOW without running the pipeline. This is cheap, so every screened
validator can be paired before a full arm is paid for.

The counting mirrors the committed 2x2 paired analysis (ocr_eval_workbench ``paired_analysis.py``):

* ``OutcomeCounts``: both correct, primary only correct, validator only correct, both wrong;
* validator rescue rate = validator-only-correct / primary errors; shared-error Jaccard = both wrong / error union;
  phi correlation of the two correctness variables;
* confidence block: HIGH when the two readings agree; HIGH coverage, HIGH precision, escaped HIGH-wrong (of ALL
  rows, and also of HIGH rows), LOW error recall = LOW-wrong / all primary errors;
* a duplicate (document, field) row raises; a row without scored correctness is skipped and counted; no scored row
  at all raises.

Difference from the repository: the real analysis reads approved snapshot rows with canonical-match flags; the demo
builds the rows from simulated readings. The committed tool is the only part of the ladder with code in the repository.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Iterable, Mapping, Sequence

import routing as R
from arms import ArmConfig, make_profile, pool_counts, run_repeats, summarize
from catalogue import RoleSetting, get_model, parse_spec
from pipeline_calc import resolve_role
from simulate import Cell, agree, make_cells, read_all

PRIMARY_SEED = 41     # saved primary outputs (one run of the primary alone)
VALIDATOR_SEED = 31   # saved validator-only outputs (the screening run)
FULL_ARM_SEEDS = (101, 102, 103)


class PairedAnalysisError(ValueError):
    """Raised when paired evidence is incomplete or incompatible (same cases as the repository)."""


def _ratio(num: int, den: int) -> float | None:
    return num / den if den else None


@dataclass
class OutcomeCounts:
    """2x2 correctness counts for one scope."""

    total: int = 0
    both_correct: int = 0
    primary_only_correct: int = 0
    validator_only_correct: int = 0
    both_wrong: int = 0

    def add(self, primary_correct: bool, validator_correct: bool) -> None:
        self.total += 1
        if primary_correct and validator_correct:
            self.both_correct += 1
        elif primary_correct:
            self.primary_only_correct += 1
        elif validator_correct:
            self.validator_only_correct += 1
        else:
            self.both_wrong += 1

    @property
    def primary_error_count(self) -> int:
        return self.validator_only_correct + self.both_wrong

    @property
    def validator_error_count(self) -> int:
        return self.primary_only_correct + self.both_wrong

    def phi(self) -> float | None:
        num = self.both_correct * self.both_wrong - self.primary_only_correct * self.validator_only_correct
        den = ((self.both_correct + self.primary_only_correct) * (self.validator_only_correct + self.both_wrong)
               * (self.both_correct + self.validator_only_correct) * (self.primary_only_correct + self.both_wrong)) ** 0.5
        return num / den if den else None

    def to_dict(self) -> dict[str, Any]:
        disagreement = self.primary_only_correct + self.validator_only_correct
        return {
            **asdict(self),
            "primary_error_count": self.primary_error_count,
            "validator_error_count": self.validator_error_count,
            "validator_rescue_rate": _ratio(self.validator_only_correct, self.primary_error_count),
            "primary_rescue_rate": _ratio(self.primary_only_correct, self.validator_error_count),
            "useful_disagreement_rate": _ratio(disagreement, self.total),
            "shared_error_jaccard": _ratio(self.both_wrong, disagreement + self.both_wrong),
            "phi_correlation": self.phi(),
        }


def _bool(value: Any) -> bool | None:
    if isinstance(value, bool):
        return value
    text = str(value).strip().upper()
    if text in {"TRUE", "Y", "YES", "1"}:
        return True
    if text in {"FALSE", "N", "NO", "0"}:
        return False
    return None


def analyze_rows(rows: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """Paired analysis of rows with document_id, field_name, primary_gt_canonical_match, validator_gt_canonical_match
    and primary_validator_canonical_match (agreement). Mirrors ``analyze_paired_rows`` without hashes and artifacts."""
    raw = list(rows)
    seen: set[tuple[str, str]] = set()
    scored: list[tuple[bool, bool, bool | None]] = []
    skipped = 0
    for row in raw:
        document = str(row.get("document_id", "")).strip()
        field = str(row.get("field_name", "")).strip()
        if not document or not field:
            raise PairedAnalysisError("paired row requires document and field")
        key = (document, field)
        if key in seen:
            raise PairedAnalysisError(f"duplicate paired row: {document}:{field}")
        seen.add(key)
        p, v = _bool(row.get("primary_gt_canonical_match")), _bool(row.get("validator_gt_canonical_match"))
        if p is None or v is None:
            skipped += 1
            continue
        scored.append((p, v, _bool(row.get("primary_validator_canonical_match"))))
    if not scored:
        raise PairedAnalysisError("no scored paired rows available")
    overall = OutcomeCounts()
    high_counts, low_counts = OutcomeCounts(), OutcomeCounts()
    high = low = high_wrong = low_wrong = unknown = 0
    for p, v, agreement in scored:
        overall.add(p, v)
        if agreement is True:
            high += 1
            high_wrong += not p
            high_counts.add(p, v)
        elif agreement is False:
            low += 1
            low_wrong += not p
            low_counts.add(p, v)
        else:
            unknown += 1
    total = high + low
    confidence = {
        "rows": total, "high": high, "low": low,
        "low_rate": _ratio(low, total),
        "high_coverage": _ratio(high, total),
        "high_precision": _ratio(high - high_wrong, high),
        "escaped_high_wrong": _ratio(high_wrong, total),
        "escaped_high_wrong_high_rows": _ratio(high_wrong, high),
        "escaped_high_wrong_count": high_wrong,
        "low_wrong_count": low_wrong,
        "low_error_recall": _ratio(low_wrong, overall.primary_error_count),
        "agreement_unknown": unknown,
        "high_matrix": high_counts.to_dict(), "low_matrix": low_counts.to_dict(),
    }
    return {"rows_input": len(raw), "rows_scored": len(scored), "rows_skipped_unscored": skipped,
            "overall": overall.to_dict(), "confidence": confidence}


def pair_rows(cells: Sequence[Cell], primary: Sequence[str], validator: Sequence[str]) -> list[dict[str, Any]]:
    """Build paired rows from two lists of readings aligned with ``cells``."""
    return [{"document_id": str(c.doc), "field_name": c.field,
             "primary_gt_canonical_match": p == c.truth, "validator_gt_canonical_match": v == c.truth,
             "primary_validator_canonical_match": agree(p, v)} for c, p, v in zip(cells, primary, validator)]


def predict(primary_spec: str, validator_spec: str, n_docs: int, repeats: int = 3,
            prefixes: Sequence[str] = R.REASONING_PREFIXES) -> list[dict[str, Any]]:
    """Pair repeat i of the saved primary outputs with repeat i of the saved validator-only outputs."""
    cells = make_cells(n_docs)
    out = []
    p_label, p_effort = parse_spec(primary_spec)
    v_label, v_effort = parse_spec(validator_spec)
    p_rc = resolve_role("primary", RoleSetting(p_label, p_effort), "whole_page", 1, prefixes)
    v_rc = resolve_role("validator", RoleSetting(v_label, v_effort), "whole_page", 1, prefixes)
    p_delta = get_model(p_label).profile(p_rc.pkey).acc_delta
    v_delta = get_model(v_label).profile(v_rc.pkey).acc_delta
    for repeat in range(repeats):
        p = read_all(get_model(p_label), p_delta, cells, PRIMARY_SEED, "primary", repeat)
        v = read_all(get_model(v_label), v_delta, cells, VALIDATOR_SEED, "validator", repeat)
        out.append(analyze_rows(pair_rows(cells, p, v)))
    return out


def pooled(analyses: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Pool several paired analyses (sum counts, then divide)."""
    keys = ("both_correct", "primary_only_correct", "validator_only_correct", "both_wrong")
    counts = OutcomeCounts()
    for a in analyses:
        for key in keys:
            setattr(counts, key, getattr(counts, key) + a["overall"][key])
        counts.total += a["overall"]["total"]
    rows = sum(a["confidence"]["rows"] for a in analyses)
    high = sum(a["confidence"]["high"] for a in analyses)
    high_wrong = sum(a["confidence"]["escaped_high_wrong_count"] for a in analyses)
    low = sum(a["confidence"]["low"] for a in analyses)
    low_wrong = sum(a["confidence"]["low_wrong_count"] for a in analyses)
    d = counts.to_dict()
    return {"rows": rows, "low": low, "high": high,
            "low_rate": _ratio(low, rows), "high_coverage": _ratio(high, rows),
            "high_precision": _ratio(high - high_wrong, high),
            "escaped_high_wrong": _ratio(high_wrong, rows), "escaped_high_wrong_count": high_wrong,
            "low_error_recall": _ratio(low_wrong, counts.primary_error_count),
            "primary_only_correct": counts.primary_only_correct,
            "validator_only_correct": counts.validator_only_correct,
            "both_wrong": counts.both_wrong, "rescue_rate": d["validator_rescue_rate"],
            "jaccard": d["shared_error_jaccard"], "phi": d["phi_correlation"]}


def full_arm_low_rates(primary_spec: str, validator_spec: str, n_docs: int,
                       seeds: Sequence[int] = FULL_ARM_SEEDS, form: str = "form_w") -> list[float]:
    """LOW rate of full-pipeline arms (fresh noise seeds): the thing the offline prediction is compared with."""
    profile = make_profile(form, primary_spec, validator_spec)
    runs = run_repeats(ArmConfig("full", profile, n_docs), seeds)
    return [summarize(r.counts)["low_rate"] for r in runs]


def pooled_full_arm(primary_spec: str, validator_spec: str, n_docs: int, seeds: Sequence[int] = FULL_ARM_SEEDS,
                    form: str = "form_w") -> dict[str, Any]:
    profile = make_profile(form, primary_spec, validator_spec)
    runs = run_repeats(ArmConfig("full", profile, n_docs), seeds)
    return summarize(pool_counts([r.counts for r in runs]))
