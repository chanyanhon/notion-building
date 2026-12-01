#!/usr/bin/env python3
"""Run-to-run stability of the predicted VALUES across repeats of one arm. SIMULATION runs only.

    python3 tools/variance.py --runs runs/aa_noise --arm baseline

Mirrors the majority-vote analysis of ocr_eval_mlflow/variance/analyzer.py as read: for every document and
field, the share of repeats that agree with the most common value; HIGH when all repeats agree, MEDIUM from
80 percent, LOW below; per field the average consistency and the share of 'always the same'. It measures how
STABLE the output is, not whether it is CORRECT (a field can be stable and wrong). Needs at least 2 repeats.
check_parity.py compares this copy with the real analyzer.

Exit codes: 0 ok, 1 not enough repeats or no common documents, 2 bad usage.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DemoError, banner, load_json  # noqa: E402


def value_key(value: Any) -> str:
    try:
        return json.dumps(value, ensure_ascii=False, sort_keys=True, default=str, separators=(",", ":"))
    except (TypeError, ValueError):
        return repr(value)


def band(consistency_pct: float) -> str:
    if consistency_pct == 100.0:
        return "HIGH"
    if consistency_pct >= 80.0:
        return "MEDIUM"
    return "LOW"


def analyse_field(values: tuple[Any, ...]) -> dict[str, Any]:
    counts: dict[str, tuple[int, Any]] = {}
    for value in values:
        key = value_key(value)
        count, first_value = counts.get(key, (0, value))
        counts[key] = (count + 1, first_value)
    _, (agreement, majority) = max(counts.items(), key=lambda item: item[1][0])
    pct = round(agreement / len(values) * 100, 2)
    return {"unique_values": len(counts), "majority_value": majority, "agreement_count": agreement,
            "consistency_pct": pct, "confidence": band(pct)}


def analyze(runs: list[tuple[str, dict[str, dict[str, Any]]]], field_names: list[str] | None = None) -> dict[str, Any]:
    """runs: [(run_id, {document: {field: value}})]. Returns documents, per-field aggregates and excluded documents."""
    if len(runs) < 2:
        raise DemoError("variance analysis requires at least 2 runs")
    ids = [run_id for run_id, _ in runs]
    if len(set(ids)) != len(ids):
        raise DemoError("variance run_ids must be unique")
    common = set(runs[0][1])
    every = set(runs[0][1])
    for _, docs in runs[1:]:
        common &= set(docs)
        every |= set(docs)
    if not common:
        raise DemoError("variance analysis has no common documents")
    if field_names is None:
        names = tuple(sorted({f for _, docs in runs for d in common for f in docs[d]}))
    else:
        names = tuple(field_names)
    documents = {d: {f: analyse_field(tuple(docs[d].get(f) for _, docs in runs)) for f in names} for d in sorted(common)}
    aggregates = []
    for f in names:
        fields = [documents[d][f] for d in documents]
        total = len(fields)
        average = round(sum(x["consistency_pct"] for x in fields) / total, 2) if total else 0.0
        high = sum(x["confidence"] == "HIGH" for x in fields)
        medium = sum(x["confidence"] == "MEDIUM" for x in fields)
        low = sum(x["confidence"] == "LOW" for x in fields)
        aggregates.append({"field_name": f, "avg_consistency_pct": average,
                           "always_same_pct": round(high / total * 100, 2) if total else 0.0,
                           "variance_score": round(100.0 - average, 2), "total_documents": total,
                           "high_count": high, "medium_count": medium, "low_count": low})
    return {"run_ids": ids, "documents": documents, "field_aggregates": aggregates,
            "excluded_documents": sorted(every - common)}


def load_arm(runs: Path, arm: str) -> list[tuple[str, dict[str, dict[str, Any]]]]:
    loaded = []
    for run_dir in sorted(p for p in Path(runs).iterdir() if (p / "run.json").is_file()):
        meta = load_json(run_dir / "run.json")
        if meta["role"] != arm:
            continue
        docs: dict[str, dict[str, Any]] = {}
        with (run_dir / "predictions.csv").open(encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                docs.setdefault(row["FileName"], {})[row["field"]] = row["predicted"]
        loaded.append((meta["run_id"], docs))
    return loaded


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--runs", type=Path, required=True)
    p.add_argument("--arm", choices=["baseline", "candidate"], default="baseline")
    args = p.parse_args(argv)
    banner()
    try:
        report = analyze(load_arm(args.runs, args.arm))
    except (DemoError, FileNotFoundError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"value stability across {len(report['run_ids'])} {args.arm} repeats "
          f"({len(report['documents'])} documents; majority vote: HIGH = identical in every repeat, MEDIUM >= 80 percent, LOW below)")
    print(f"{'field':14} {'avg consistency':>15} {'always same':>12} {'HIGH':>5} {'MEDIUM':>7} {'LOW':>4}")
    for a in report["field_aggregates"]:
        print(f"{a['field_name']:14} {a['avg_consistency_pct']:>14.2f}% {a['always_same_pct']:>11.2f}% "
              f"{a['high_count']:>5} {a['medium_count']:>7} {a['low_count']:>4}")
    print("stability is not correctness: a value can repeat identically and be wrong")
    if len(report["run_ids"]) < 5:
        print("note: with fewer than 5 repeats any disagreement is below 80 percent, so MEDIUM cannot occur")
    return 0


if __name__ == "__main__":
    sys.exit(main())
