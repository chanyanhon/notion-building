"""Execution-contract tagging and the comparability verdicts (SIMULATION data, real verdict semantics).

Two things are mirrored from the repository:

* ``ocr_eval_mlflow`` matrix runner: the ``execution_contract`` it RECORDS has exactly four keys: ``parallel``
  (default true), ``document_concurrency`` (default 1), ``request_timeout_s`` (default 120.0) and ``max_retries``
  (default 3). The docs list eight attributes (parallelism, document concurrency, timeout, retries, provider route,
  image detail, temperature, reasoning effort). Four of them are not in the record.
* ``ocr_eval_workbench`` ``catalog/comparability.py``: two runs are compared on SIX items: form, dataset release,
  evaluation hash, document-set hash, field-policy hash and execution-contract hash.
    - an item that is missing (None or empty) on either side is UNAVAILABLE;
    - an item that differs is FAIL;
    - any UNAVAILABLE gives the status UNAVAILABLE (it wins over a mismatch);
    - otherwise any FAIL gives NOT_COMPARABLE; otherwise PASS.
  A separate ``identity_scope`` check is PASS only when form and dataset release both PASS.

The docs say "if any execution-contract value is missing in the baseline, latency is not comparable". The code does
not use the words NOT_COMPARABLE for a MISSING value: it says UNAVAILABLE. Both mean "do not compare latency", but a
reader who greps for NOT_COMPARABLE will not find the missing-data case.
"""

from __future__ import annotations

from typing import Any, Mapping

from common import short_hash

RECORDED_KEYS = ("parallel", "document_concurrency", "request_timeout_s", "max_retries")
DEFAULT_CONTRACT: dict[str, Any] = {"parallel": True, "document_concurrency": 1, "request_timeout_s": 120.0,
                                    "max_retries": 3}
# Attribute list of the docs, and the recorded key each one maps to (None = not recorded). Mapped by name: the docs
# say "primary/validator parallelism" and the record has one boolean ``parallel``; the mapping is a reading, not a proof.
DOCUMENTED_ATTRIBUTES: dict[str, str | None] = {
    "parallelism": "parallel",
    "document concurrency": "document_concurrency",
    "timeout": "request_timeout_s",
    "retries": "max_retries",
    "provider route": None,
    "image detail": None,
    "temperature": None,
    "reasoning effort": None,
}
COMPARED_ITEMS = ("form", "dataset_release", "evaluation_hash", "document_set_hash", "field_policy_hash",
                  "execution_contract_hash")
PASS, FAIL, UNAVAILABLE, NOT_COMPARABLE = "PASS", "FAIL", "UNAVAILABLE", "NOT_COMPARABLE"


def contract_hash(contract: Mapping[str, Any] | None) -> str | None:
    """Hash of the recorded contract (None when nothing was recorded). Only the four recorded keys count."""
    if not contract:
        return None
    return "sha256:" + short_hash({k: contract.get(k) for k in RECORDED_KEYS}, 16)


def tag_run(contract: Mapping[str, Any] | None, extras: Mapping[str, Any] | None = None) -> list[tuple[str, str, str]]:
    """(documented attribute, status, value) for each of the eight documented attributes of one run."""
    out = []
    for attribute, key in DOCUMENTED_ATTRIBUTES.items():
        if key is None:
            note = (extras or {}).get(attribute)
            out.append((attribute, "NOT RECORDED", "-" if note is None else f"{note} (only in your notes)"))
        elif not contract or contract.get(key) in (None, ""):
            out.append((attribute, "MISSING", "-"))
        else:
            out.append((attribute, "recorded", str(contract[key])))
    return out


def run_context(form: str | None, dataset_release: str | None, contract: Mapping[str, Any] | None,
                evaluation_hash: str | None = "eval-1", document_set_hash: str | None = "docs-1",
                field_policy_hash: str | None = "policy-1") -> dict[str, Any]:
    """The six comparability items of one run."""
    return {"form": form, "dataset_release": dataset_release, "evaluation_hash": evaluation_hash,
            "document_set_hash": document_set_hash, "field_policy_hash": field_policy_hash,
            "execution_contract_hash": contract_hash(contract)}


def _check_equal(checks: dict[str, str], mismatches: list[str], name: str, left: Any, right: Any) -> None:
    if left is None or right is None or left == "" or right == "":
        checks[name] = UNAVAILABLE
        mismatches.append(f"{name} unavailable")
    elif left == right:
        checks[name] = PASS
    else:
        checks[name] = FAIL
        mismatches.append(f"{name} mismatch")


def compare_pair_context(left: Mapping[str, Any], right: Mapping[str, Any]) -> dict[str, Any]:
    """Mirror of the workbench comparison. Returns status, per-item checks and the mismatch list."""
    checks: dict[str, str] = {}
    mismatches: list[str] = []
    for name in COMPARED_ITEMS:
        _check_equal(checks, mismatches, name, left.get(name), right.get(name))
    checks["identity_scope"] = PASS if checks.get("form") == PASS and checks.get("dataset_release") == PASS else FAIL
    if any(v == UNAVAILABLE for v in checks.values()):
        status = UNAVAILABLE
    elif any(v == FAIL for v in checks.values()):
        status = NOT_COMPARABLE
    else:
        status = PASS
    return {"status": status, "checks": checks, "mismatches": mismatches}


def latency_comparability(left: Mapping[str, Any] | None, right: Mapping[str, Any] | None) -> str:
    """The docs rule for latency: needs the contract on BOTH sides and equal; concurrency above 1 is load evidence."""
    if not left or not right or any(left.get(k) in (None, "") or right.get(k) in (None, "") for k in RECORDED_KEYS):
        return "not comparable (a contract value is missing: the docs rule; the code verdict is UNAVAILABLE)"
    if contract_hash(left) != contract_hash(right):
        diff = [k for k in RECORDED_KEYS if left[k] != right[k]]
        return f"not comparable (contracts differ on: {', '.join(diff)})"
    if left["document_concurrency"] > 1:
        return "comparable only as LOAD evidence (document concurrency above 1 is not a baseline)"
    return "comparable"


def scenarios() -> dict[str, dict[str, Any]]:
    """Named pairs of runs (SIMULATION). Each has a story line and the verdict the real semantics give."""
    base = dict(DEFAULT_CONTRACT)
    variant = lambda **k: {**base, **k}  # noqa: E731
    right = variant
    return {
        "identical": {
            "story": "same form, release, hashes and contract",
            "left": run_context("form_x", "rel-3", base), "right": run_context("form_x", "rel-3", base),
            "left_contract": base, "right_contract": base, "extras": {}},
        "concurrency": {
            "story": "candidate ran with document concurrency 3, baseline with 1",
            "left": run_context("form_x", "rel-3", base), "right": run_context("form_x", "rel-3", right(document_concurrency=3)),
            "left_contract": base, "right_contract": right(document_concurrency=3), "extras": {}},
        "timeout": {
            "story": "harness request timeout 120 s against 300 s (the service read timeout)",
            "left": run_context("form_x", "rel-3", base), "right": run_context("form_x", "rel-3", right(request_timeout_s=300.0)),
            "left_contract": base, "right_contract": right(request_timeout_s=300.0), "extras": {}},
        "missing_baseline_contract": {
            "story": "the baseline was run before the contract was recorded",
            "left": run_context("form_x", "rel-3", None), "right": run_context("form_x", "rel-3", base),
            "left_contract": None, "right_contract": base, "extras": {}},
        "dataset_release": {
            "story": "candidate scored on a newer dataset release",
            "left": run_context("form_x", "rel-3", base), "right": run_context("form_x", "rel-4", base),
            "left_contract": base, "right_contract": base, "extras": {}},
        "missing_and_mismatch": {
            "story": "baseline contract missing AND a different dataset release: UNAVAILABLE wins over a mismatch",
            "left": run_context("form_x", "rel-3", None), "right": run_context("form_x", "rel-4", base),
            "left_contract": None, "right_contract": base, "extras": {}},
        "blind_spot": {
            "story": "reasoning effort low against medium: the four recorded keys are identical, so the contract hash does not see it (another identity hash may cover it; not confirmed here)",
            "left": run_context("form_x", "rel-3", base), "right": run_context("form_x", "rel-3", base),
            "left_contract": base, "right_contract": base,
            "extras": {"reasoning effort": "low"}, "right_extras": {"reasoning effort": "medium"}},
    }


def exit_code_for(status: str) -> int:
    """0 PASS, 1 NOT_COMPARABLE, 3 UNAVAILABLE (cannot decide)."""
    return {PASS: 0, NOT_COMPARABLE: 1, UNAVAILABLE: 3}[status]
