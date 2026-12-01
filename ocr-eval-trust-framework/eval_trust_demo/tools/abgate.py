#!/usr/bin/env python3
"""Score runs against a ground-truth version, then gate a candidate against baseline repeats. SIMULATION runs only.

    python3 tools/abgate.py score --runs runs/good_fix --gt datasets/invoice_demo/versions/v1.1 \\
                                  --bu-gt datasets/invoice_demo/bu_reported_cases/20261123
    python3 tools/abgate.py gate  --runs runs/good_fix --target vendorName [--strict] [--json out.json]

`score` stores metrics next to each run together with a comparability CONTEXT: form, dataset release (version and
ground-truth hash), evaluation hash, document-set hash, field-policy hash and execution-contract hash. Correctness
is the canonical comparison (exact or canonical match), as in the experiment scorer.
`gate` first checks the comparability of ALL runs (the contract of ocr_eval_workbench/catalog/comparability.py):
 - a different item in any run -> NOT_COMPARABLE, exit 2;
 - a missing item in any run   -> UNAVAILABLE, exit 3 (a missing item is never treated as 'same');
only then does it apply the gates. The gate rules themselves (worst baseline repeat, baseline spread as the noise
tolerance, named documents, the BU pack) are DEMO CHOICES that follow the series guidance, not a copy of production code.
Latency measured with more than one worker is load evidence: the p95 gate is shown but not applied (demo choice).

Exit codes: 0 PASS, 1 FAIL (a gate failed), 2 NOT_COMPARABLE or bad usage, 3 UNAVAILABLE.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comparability import compare_arms  # noqa: E402
from common import (  # noqa: E402
    DEMO_ROOT, EXIT_FAIL, EXIT_OK, EXIT_UNDECIDED, EXIT_USAGE, GT_REL, SCOPE_REL, SIMULATION_TAG, DemoError, banner,
    compare_value, digest, gt_cells, load_json, ratio, read_gt, save_json, sha256_file,
)

DEFAULT_GATES = DEMO_ROOT / "gates.json"
METRIC_KEYS = ("accuracy", "exact_accuracy", "target_recall", "blank_false_positive", "high_coverage",
               "high_precision", "escaped_high_wrong")


class NotComparable(DemoError):
    """Bad usage of the gate (for example no score.json): exit 2."""


# ------------------------------------------------------------------ scoring


def load_gt(version_dir: Path, skip: set[str]) -> tuple[dict, str]:
    cells = gt_cells(read_gt(version_dir / GT_REL))
    scope = load_json(version_dir / SCOPE_REL)  # partial ground truth: only confirmed (doc, field) pairs count
    if scope is not None:
        allowed = {(doc, f) for doc, fields in scope.items() for f in fields}
        cells = {k: v for k, v in cells.items() if k in allowed}
    return {k: v for k, v in cells.items() if k[1] not in skip}, sha256_file(version_dir / GT_REL)


def read_predictions(run_dir: Path) -> dict:
    with (run_dir / "predictions.csv").open(encoding="utf-8", newline="") as fh:
        return {(r["FileName"], r["field"]): (r["predicted"], r["confidence"]) for r in csv.DictReader(fh)}


def score_cells(gt: dict, preds: dict) -> list[dict]:
    out = []
    for (doc, field), truth in gt.items():
        predicted, confidence = preds.get((doc, field), ("", "LOW"))
        match = compare_value(field, predicted, truth)
        out.append({
            "key": f"{doc}|{field}", "field": field,
            "truth_blank": truth.strip() == "", "pred_blank": predicted.strip() == "",
            "correct": match["canonical_match"], "exact": match["exact_match"], "high": confidence.upper() == "HIGH",
        })
    return out


def metrics(cells: list[dict], target: str) -> dict:
    n = len(cells)
    high = [c for c in cells if c["high"]]
    blanks = [c for c in cells if c["truth_blank"]]
    tgt = [c for c in cells if c["field"] == target and not c["truth_blank"]]
    high_ok = sum(c["correct"] for c in high)
    return {
        "cells": n,
        "accuracy": ratio(sum(c["correct"] for c in cells), n),
        "exact_accuracy": ratio(sum(c["exact"] for c in cells), n),
        "target_recall": ratio(sum(c["correct"] for c in tgt), len(tgt)),
        "blank_false_positive": ratio(sum(not c["pred_blank"] for c in blanks), len(blanks)),
        "high_coverage": ratio(len(high), n),
        "high_precision": ratio(high_ok, len(high)),
        "escaped_high_wrong": ratio(len(high) - high_ok, n),  # HIGH-but-wrong cells over ALL cells
    }


def run_dirs(runs: Path) -> list[Path]:
    return sorted(p for p in Path(runs).iterdir() if (p / "run.json").is_file())


def build_context(gt_dir: Path, gt_sha: str, gt: dict, bu_sha: str | None, skip: set[str], target: str, contract) -> dict:
    """The comparability context of one scored run (SIMULATION: names and hashes are derived from invented data)."""
    dataset = Path(gt_dir).resolve().parent.parent.name
    return {
        "form": dataset,
        # DEMO CHOICE: the hash is part of the release identity, so a hand-edited version with the same name differs.
        "dataset_release": f"{dataset}:{Path(gt_dir).name}@{gt_sha[:12]}",
        "evaluation_hash": digest({"comparator": "canonical", "target": target, "metrics": sorted(METRIC_KEYS)}),
        "document_set_hash": digest({"documents": sorted({doc for doc, _ in gt}), "bu_snapshot": bu_sha}),
        "field_policy_hash": digest({"skip_columns": sorted(skip)}),
        "execution_contract_hash": digest(contract) if contract else None,
    }


def cmd_score(args) -> int:
    cfg = load_json(args.gates, {})
    skip = set(cfg.get("skip_columns", []))
    gt, gt_sha = load_gt(args.gt, skip)
    bu = load_gt(args.bu_gt, skip) if args.bu_gt else None
    targets = [d for d in run_dirs(args.runs) if not args.run or d.name in args.run]
    if not targets:
        print("ERROR: no runs selected", file=sys.stderr)
        return EXIT_USAGE
    for d in targets:
        preds = read_predictions(d)
        meta = load_json(d / "run.json")
        main_cells = score_cells(gt, preds)
        context = build_context(args.gt, gt_sha, gt, bu[1] if bu else None, skip, args.target, meta.get("execution_contract"))
        result = {"simulation": SIMULATION_TAG, "gt_version": args.gt.name, "gt_sha256": gt_sha,
                  "context": context, "metrics": metrics(main_cells, args.target),
                  "correct": {c["key"]: c["correct"] for c in main_cells}}
        if bu:
            bu_cells = score_cells(bu[0], preds)
            result.update(bu_gt_sha256=bu[1], bu_metrics=metrics(bu_cells, args.target),
                          bu_correct={c["key"]: c["correct"] for c in bu_cells})
        save_json(d / "score.json", result)
        print(f"scored {d.name}: accuracy {result['metrics']['accuracy']:.4f} on {args.gt.name} ({gt_sha[:8]})")
    return EXIT_OK


# ------------------------------------------------------------------ gating


def p95(values: list[float]) -> float:
    ordered = sorted(values)
    return ordered[max(0, math.ceil(0.95 * len(ordered)) - 1)]


def majority_flips(base: list[dict], cand: list[dict]) -> tuple[list[str], list[str]]:
    """Cells whose majority outcome across repeats got worse / better."""
    worse, better = [], []
    for key in base[0]:
        was = sum(r[key] for r in base) * 2 > len(base)
        now = sum(r[key] for r in cand) * 2 > len(cand)
        if was and not now:
            worse.append(key)
        elif now and not was:
            better.append(key)
    return worse, better


def consistent_regressions(base: list[dict], cand: list[dict]) -> list[str]:
    """Cells right in EVERY baseline repeat and wrong in EVERY candidate repeat (for example 3/3 -> 0/3)."""
    return [k for k in base[0] if all(r[k] for r in base) and not any(r[k] for r in cand)]


def pair_flips(a: dict, b: dict) -> int:
    return sum(a[k] != b[k] for k in a)


def check_comparability(runs: list[tuple[dict, dict]]) -> int | None:
    """Print and return an exit code when the runs are not comparable, else None."""
    status, problems = compare_arms([s.get("context", {}) for _, s in runs])
    if status == "PASS":
        return None
    for m, s in runs:
        ctx = s.get("context", {})
        print(f"  {m['run_id']}: {ctx.get('dataset_release') or 'release unavailable'}, "
              f"contract {ctx.get('execution_contract_hash') or 'unavailable'}")
    detail = ", ".join(problems)
    if status == "UNAVAILABLE":
        print(f"UNAVAILABLE: {detail}; a missing item is never treated as 'same', so the arms cannot be called "
              "comparable (score again, or rerun with an execution contract)", file=sys.stderr)
        return EXIT_UNDECIDED
    extra = ("; runs were scored against different ground truth; arms are never compared across versions"
             if "dataset_release mismatch" in problems else "")
    print(f"NOT COMPARABLE: {detail}{extra}", file=sys.stderr)
    return EXIT_USAGE


def cmd_gate(args) -> int:
    cfg = load_json(args.gates, {})
    tolerant = cfg.get("noise_tolerant", True) and not args.strict
    runs = []
    for d in run_dirs(args.runs):
        score, meta = load_json(d / "score.json"), load_json(d / "run.json")
        if score is None:
            raise NotComparable(f"{d.name} has no score.json (run `score` first)")
        runs.append((meta, score))
    base = [(m, s) for m, s in runs if m["role"] == "baseline"]
    cand = [(m, s) for m, s in runs if m["role"] == "candidate"]
    if not base or not cand:
        raise NotComparable("need at least one baseline run and one candidate run")
    blocked = check_comparability(runs)
    if blocked is not None:
        return blocked
    gt_version, gt_sha = base[0][1]["gt_version"], base[0][1]["gt_sha256"]
    print(f"ground truth {gt_version} ({gt_sha[:8]}); baseline x{len(base)}, candidate x{len(cand)}; "
          f"noise tolerance {'ON (baseline spread)' if tolerant else 'OFF (strict)'}")
    if min(len(base), len(cand)) < 3:
        print("WARNING: fewer than 3 repeats per arm; spread and majority are weak evidence")

    gates: list[dict] = []

    def metric_gate(name: str, key: str, higher_better: bool, extra: float = 0.0) -> None:
        b = [s["metrics"][key] for _, s in base]
        c = [s["metrics"][key] for _, s in cand]
        spread = max(b) - min(b) if tolerant else 0.0
        base_worst = min(b) if higher_better else max(b)
        cand_worst = min(c) if higher_better else max(c)
        limit = base_worst - spread - extra if higher_better else base_worst + spread + extra
        ok = cand_worst >= limit if higher_better else cand_worst <= limit
        gates.append({"gate": name, "baseline_worst": round(base_worst, 4), "tolerance": round(spread + extra, 4),
                      "candidate_worst": round(cand_worst, 4), "ok": ok})

    metric_gate("target_recall_not_lost", "target_recall", True)
    metric_gate("blank_false_positive_not_higher", "blank_false_positive", False)
    metric_gate("accuracy_not_lower", "accuracy", True)
    metric_gate("high_precision_not_lower", "high_precision", True)
    metric_gate("high_coverage_drop_le_2pts", "high_coverage", True, cfg.get("max_high_coverage_drop", 0.02))
    metric_gate("escaped_high_wrong_not_higher", "escaped_high_wrong", False)

    mean = lambda xs: sum(xs) / len(xs)  # noqa: E731
    b_acc = [s["metrics"]["accuracy"] for _, s in base]
    delta = mean([s["metrics"]["accuracy"] for _, s in cand]) - mean(b_acc)
    floor = cfg.get("min_overall_delta", -0.002) - ((max(b_acc) - min(b_acc)) if tolerant else 0.0)
    gates.append({"gate": "overall_delta_ge_-0.2pts", "baseline_worst": None, "tolerance": round(floor, 4),
                  "candidate_worst": round(delta, 4), "ok": delta >= floor})

    base_ok, cand_ok = [s["correct"] for _, s in base], [s["correct"] for _, s in cand]
    worse, better = majority_flips(base_ok, cand_ok)
    hard = [k for k in consistent_regressions(base_ok, cand_ok) if k.endswith("|" + args.target)]
    watch = [k for k in worse if k.endswith("|" + args.target) and k not in hard]
    gates.append({"gate": "no_target_doc_consistently_worse", "baseline_worst": 0, "tolerance": 0,
                  "candidate_worst": len(hard), "ok": not hard})

    if "bu_correct" in base[0][1]:
        bu_worse, bu_better = majority_flips([s["bu_correct"] for _, s in base], [s["bu_correct"] for _, s in cand])
        gates.append({"gate": "bu_pack_no_case_worse", "baseline_worst": 0, "tolerance": 0,
                      "candidate_worst": len(bu_worse), "ok": not bu_worse})
    else:
        bu_worse, bu_better = [], []

    workers = max(m.get("execution_contract", {}).get("concurrency", 1) for m, _ in runs)
    bp = [p95(m["latencies_s"]) for m, _ in base]
    cp = [p95(m["latencies_s"]) for m, _ in cand]
    limit = max(bp) * (1 + cfg.get("max_p95_increase", 0.25))
    gates.append({"gate": "p95_latency_le_+25pct", "baseline_worst": round(max(bp), 2), "tolerance": round(limit, 2),
                  "candidate_worst": round(max(cp), 2), "ok": workers > 1 or max(cp) <= limit,
                  "load_evidence": workers > 1})
    failed = sum(m["failed_documents"] for m, _ in cand)
    gates.append({"gate": "no_failed_documents", "baseline_worst": 0, "tolerance": 0, "candidate_worst": failed, "ok": failed == 0})

    print(f"\n{'gate':34} {'base worst':>10} {'tolerance':>10} {'cand worst':>10}  verdict")
    for g in gates:
        bw = "-" if g["baseline_worst"] is None else g["baseline_worst"]
        verdict = "LOAD (not applied)" if g.get("load_evidence") else ("PASS" if g["ok"] else "FAIL")
        print(f"{g['gate']:34} {bw!s:>10} {g['tolerance']!s:>10} {g['candidate_worst']!s:>10}  {verdict}")
    if workers > 1:
        print(f"note: the runs used up to {workers} workers; latency under load is load evidence, not a latency "
              "comparison, so the p95 gate is not applied (demo choice)")

    aa = [pair_flips(a[1]["correct"], b[1]["correct"]) for a, b in itertools.combinations(base, 2)]
    ab = [pair_flips(b[1]["correct"], c[1]["correct"]) for b in base for c in cand]
    print(f"\nnoise floor: two repeats of the SAME baseline differ on up to {max(aa) if aa else 0} of "
          f"{base[0][1]['metrics']['cells']} cells; baseline vs candidate differ on {mean(ab):.1f} cells on average")
    print(f"target field '{args.target}': {len(hard)} document(s) consistently worse (all baseline repeats right, "
          f"all candidate repeats wrong), {len(watch)} on the watch list (worse by majority only), "
          f"{sum(k.endswith('|' + args.target) for k in better)} better by majority")
    for k in hard:
        print(f"  WORSE  {k}")
    for k in watch:
        print(f"  watch  {k}")
    for k in bu_worse:
        print(f"  BU CASE WORSE  {k}")
    for k in bu_better:
        print(f"  BU case better {k}")

    failed_gates = [g["gate"] for g in gates if not g["ok"]]
    verdict = "PASS" if not failed_gates else "FAIL"
    print(f"\nVERDICT: {verdict}" + (f" ({', '.join(failed_gates)})" if failed_gates else "")
          + "  (evidence on SIMULATION data, not an approval)")
    if args.json:
        save_json(args.json, {"simulation": SIMULATION_TAG, "verdict": verdict, "gt_version": gt_version,
                              "gt_sha256": gt_sha, "gates": gates, "worse_target": hard, "bu_worse": bu_worse,
                              "noise_floor_cells": max(aa) if aa else 0})
    return EXIT_OK if verdict == "PASS" else EXIT_FAIL


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("score")
    s.add_argument("--runs", type=Path, required=True)
    s.add_argument("--gt", type=Path, required=True, help="a ground-truth version directory")
    s.add_argument("--bu-gt", type=Path, help="a BU snapshot directory with a scope file")
    s.add_argument("--run", action="append", help="score only this run id (repeatable)")
    s.add_argument("--target", default="vendorName")
    s.add_argument("--gates", type=Path, default=DEFAULT_GATES)
    s.set_defaults(fn=cmd_score)
    g = sub.add_parser("gate")
    g.add_argument("--runs", type=Path, required=True)
    g.add_argument("--target", required=True)
    g.add_argument("--gates", type=Path, default=DEFAULT_GATES)
    g.add_argument("--strict", action="store_true", help="no noise tolerance: worst candidate vs worst baseline exactly")
    g.add_argument("--json", type=Path)
    g.set_defaults(fn=cmd_gate)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    banner()
    try:
        return args.fn(args)
    except (DemoError, FileNotFoundError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE


if __name__ == "__main__":
    sys.exit(main())
