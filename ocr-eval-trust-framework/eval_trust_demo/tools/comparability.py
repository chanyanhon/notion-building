"""Comparability contract for two scored runs. SIMULATION values only.

Mirrors ocr_eval_workbench/catalog/comparability.py as read: six context items must be present and equal
on both sides; a missing item is UNAVAILABLE (never 'comparable'); a different item is FAIL;
status is UNAVAILABLE when any check is UNAVAILABLE, else NOT_COMPARABLE when any check is FAIL, else PASS.
Note the order: a missing item wins over a mismatch. check_parity.py compares this copy with the real one.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

CONTEXT_KEYS = ("form", "dataset_release", "evaluation_hash", "document_set_hash",
                "field_policy_hash", "execution_contract_hash")


@dataclass(frozen=True)
class ComparabilityResult:
    status: str
    checks: Mapping[str, str]
    mismatches: tuple[str, ...]

    @property
    def comparable(self) -> bool:
        return self.status == "PASS"

    def to_dict(self) -> dict[str, Any]:
        return {"status": self.status, "checks": dict(self.checks), "mismatches": list(self.mismatches)}


def _check_equal(checks: dict[str, str], mismatches: list[str], name: str, left: Any, right: Any) -> None:
    if left is None or right is None or left == "" or right == "":
        checks[name] = "UNAVAILABLE"
        mismatches.append(f"{name} unavailable")
    elif left == right:
        checks[name] = "PASS"
    else:
        checks[name] = "FAIL"
        mismatches.append(f"{name} mismatch")


def compare_pair_context(left: Mapping[str, Any], right: Mapping[str, Any]) -> ComparabilityResult:
    checks: dict[str, str] = {}
    mismatches: list[str] = []
    for name in CONTEXT_KEYS:
        _check_equal(checks, mismatches, name, left.get(name), right.get(name))
    checks["identity_scope"] = "PASS" if checks.get("form") == "PASS" and checks.get("dataset_release") == "PASS" else "FAIL"
    if any(value == "UNAVAILABLE" for value in checks.values()):
        status = "UNAVAILABLE"
    elif any(value == "FAIL" for value in checks.values()):
        status = "NOT_COMPARABLE"
    else:
        status = "PASS"
    return ComparabilityResult(status=status, checks=checks, mismatches=tuple(mismatches))


def compare_single_pair_context(context: Mapping[str, Any]) -> ComparabilityResult:
    """One context holds every required item (a check of the metadata, not of equality)."""
    checks = {name: "PASS" if context.get(name) not in (None, "") else "UNAVAILABLE" for name in CONTEXT_KEYS}
    mismatches = tuple(f"{name} unavailable" for name, status in checks.items() if status == "UNAVAILABLE")
    return ComparabilityResult(status="UNAVAILABLE" if mismatches else "PASS", checks=checks, mismatches=mismatches)


def compare_arms(contexts: list[Mapping[str, Any]]) -> tuple[str, list[str]]:
    """Every run against the first one. UNAVAILABLE beats NOT_COMPARABLE beats PASS. Returns (status, unique mismatches)."""
    first = contexts[0]
    statuses: list[str] = []
    problems: list[str] = []
    results = [compare_pair_context(first, other) for other in contexts[1:]] + [compare_single_pair_context(first)]
    for result in results:
        statuses.append(result.status)
        problems += [m for m in result.mismatches if m not in problems]
    if "UNAVAILABLE" in statuses:
        return "UNAVAILABLE", problems
    if "NOT_COMPARABLE" in statuses:
        return "NOT_COMPARABLE", problems
    return "PASS", problems
