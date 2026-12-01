#!/usr/bin/env python3
"""Generate SYNTHETIC ground truth and SIMULATED pipeline runs. SIMULATION: no real or customer data.

    python3 tools/synth.py data      --root .
    python3 tools/synth.py source    --root .
    python3 tools/synth.py runs      --root . --scenario bu_only_trap
    python3 tools/synth.py scenarios

`data` writes:
  datasets/invoice_demo/versions/v1.0/ground_truth/ground_truth.csv   60 documents, legacy root,
        with a deliberate typo in the document title on every row (the same kind of mistake as a real wrong GT)
  datasets/invoice_demo/bu_reported_cases/20261123/ground_truth/       3 "BU cases" with partial (scoped) ground truth
        (20261123 is a fixed label of the simulated snapshot, not the date of the run)
  .synth/truth.json                                                    the TRUE values the simulator uses
`source` writes two git-ignorable local files for the ledger ops fill_from_file and replace_from_file:
  local_sources/tax_ids.csv            50 invented tax ids for 60 documents (10 left blank on purpose)
  local_sources/tax_ids_corrected.csv  5 corrected tax ids
`runs` writes runs/<scenario>/{baseline,candidate}_rN/{run.json,predictions.csv}. A run is a list of predictions
only; scoring against a ground-truth version happens later (`abgate.py score`). run.json carries the (invented)
execution contract: model label, prompt label, image resolution and concurrency.

Exit codes: 0 ok, 2 bad usage (missing data or unknown scenario).
"""

from __future__ import annotations

import argparse
import csv
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    GT_REL, SCOPE_REL, SIMULATION_NOTE, SIMULATION_TAG, banner, load_json, render_gt, save_json,
)

DATASET = "invoice_demo"
BU_SNAPSHOT = "20261123"
FIELDS = ["invoiceTotal", "vendorName", "currency", "docTitle", "memo"]
LABELS = ["Invoice total", "Vendor name", "Currency", "Document title", "Memo"]
N_DOCS = 60
MAIN_DOCS = [f"DOC_{i:03d}" for i in range(1, N_DOCS + 1)]
BU_DOCS = {"BU_001": ("TKT-7", "vendorName"), "BU_002": ("TKT-3", "invoiceTotal"), "BU_003": ("TKT-5", "docTitle")}
VENDORS = ["Northwind Supply", "Bluebird Foods", "Cedar Logistics", "Delta Hardware", "Evergreen Paper",
           "Fairway Tools", "Granite Works", "Harbor Textiles", "Ironbridge Parts", "Juniper Labs"]
TRUE_TITLE = "INVOICE"
TYPO_TITLE = "INVOCE"  # what the v1.0 ground truth wrongly contains

BASE_P = {"invoiceTotal": 0.96, "vendorName": 0.94, "currency": 0.99, "docTitle": 0.99, "memo": 0.995}
HARD_BASE = {("BU_001", "vendorName"): 0.10}  # the document that was reported by BU and fails today

# The invented execution contract of every simulated run (SIMULATION).
BASE_CONTRACT = {"model": "sim-model-a", "prompt": "sim-prompt-1", "image_dpi": 200, "concurrency": 1}
# DEMO CHOICE: each extra worker adds 25 percent to every latency (load, not a slower product).
LATENCY_PER_EXTRA_WORKER = 0.25

SCENARIOS = {
    "good_fix": {
        "about": "Candidate fixes the BU document and leaves everything else alone.",
        "cand_p": {("BU_001", "vendorName"): 0.95},
        "latency_factor": 1.03,
    },
    "bu_only_trap": {
        "about": "Candidate fixes the BU document but quietly hurts eight other documents and an older BU case.",
        "cand_p": {("BU_001", "vendorName"): 0.95, ("BU_002", "invoiceTotal"): 0.05,
                   **{(d, "vendorName"): 0.15 for d in MAIN_DOCS[:8]}},
        "latency_factor": 1.05,
    },
    "aa_noise": {
        "about": "Candidate is IDENTICAL to baseline (an A/A control). Shows how much numbers move by chance.",
        "cand_p": {},
        "latency_factor": 1.0,
    },
    "latency_regress": {
        "about": "Candidate fixes the BU document but is about 60 percent slower.",
        "cand_p": {("BU_001", "vendorName"): 0.95},
        "latency_factor": 1.6,
    },
    "contract_drift": {
        "about": "Candidate behaves like baseline but ran with a lower image resolution (a different execution contract).",
        "cand_p": {},
        "latency_factor": 1.0,
        "cand_contract": {"image_dpi": 150},
    },
}


def true_values(rng: random.Random) -> dict[str, dict[str, str]]:
    truth: dict[str, dict[str, str]] = {}
    for doc in MAIN_DOCS + list(BU_DOCS):
        truth[doc] = {
            "invoiceTotal": f"{rng.randint(100, 9999)}.{rng.choice(['00', '50', '25', '75'])}",
            "vendorName": rng.choice(VENDORS),
            "currency": rng.choice(["USD", "EUR", "JPY"]),
            "docTitle": TRUE_TITLE,
            "memo": "" if rng.random() < 0.6 else f"PO-{rng.randint(1000, 9999)}",
        }
    return truth


def cmd_data(args) -> int:
    rng = random.Random("synthetic-ground-truth")
    truth = true_values(rng)
    root = args.root
    rows = [["File name"] + LABELS, ["FileName"] + FIELDS]
    for doc in MAIN_DOCS:
        v = dict(truth[doc], docTitle=TYPO_TITLE)  # the deliberate GT mistake
        rows.append([doc] + [v[f] for f in FIELDS])
    path = root / "datasets" / DATASET / "versions" / "v1.0" / GT_REL
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(render_gt(rows))

    bu_rows = [["File name"] + LABELS, ["FileName"] + FIELDS]
    scope = {}
    for doc, (_ticket, field) in BU_DOCS.items():
        bu_rows.append([doc] + [truth[doc][f] if f == field else "" for f in FIELDS])  # only the confirmed cell is filled
        scope[doc] = [field]
    bu_dir = root / "datasets" / DATASET / "bu_reported_cases" / BU_SNAPSHOT
    (bu_dir / GT_REL).parent.mkdir(parents=True, exist_ok=True)
    (bu_dir / GT_REL).write_bytes(render_gt(bu_rows))
    save_json(bu_dir / SCOPE_REL, scope)
    save_json(root / ".synth" / "truth.json", truth)
    (root / "datasets" / DATASET / "SIMULATION.txt").write_text(SIMULATION_NOTE + "\n", encoding="utf-8")
    print(f"wrote {len(MAIN_DOCS)} documents (v1.0 with a typo in docTitle) and {len(BU_DOCS)} scoped BU cases")
    return 0


def cmd_source(args) -> int:
    rng = random.Random("synthetic-local-sources")
    out = args.root / "local_sources"
    out.mkdir(parents=True, exist_ok=True)
    values = {doc: f"TX-{rng.randint(10000, 99999)}" for doc in MAIN_DOCS[:50]}
    header = [["File name", "Tax id"], ["FileName", "taxId"]]
    rows = header + [[doc, values.get(doc, "")] for doc in MAIN_DOCS]
    (out / "tax_ids.csv").write_bytes(render_gt(rows))
    fixed = {doc: f"TX-{rng.randint(10000, 99999)}" for doc in MAIN_DOCS[:5]}
    (out / "tax_ids_corrected.csv").write_bytes(render_gt(header + [[d, v] for d, v in fixed.items()]))
    (out / "SIMULATION.txt").write_text(SIMULATION_NOTE + "\n", encoding="utf-8")
    print(f"wrote {out.name}/tax_ids.csv (50 filled, 10 blank) and tax_ids_corrected.csv (5 values)")
    return 0


def contract_for(scenario: str, role: str, concurrency: int) -> dict:
    contract = dict(BASE_CONTRACT, concurrency=concurrency)
    if role == "candidate":
        contract.update(SCENARIOS[scenario].get("cand_contract", {}))
    return contract


def simulate(truth, scenario, role, repeat, seed, concurrency=1) -> tuple[list[list[str]], dict]:
    cfg = SCENARIOS[scenario]
    rng = random.Random(f"{scenario}:{role}:{repeat}:{seed}")
    load = 1.0 + LATENCY_PER_EXTRA_WORKER * (concurrency - 1)
    rows, latencies = [], []
    for doc in MAIN_DOCS + list(BU_DOCS):
        for field in FIELDS:
            p = HARD_BASE.get((doc, field), BASE_P[field])
            if role == "candidate":
                p = cfg["cand_p"].get((doc, field), p)
            right = rng.random() < p
            true = truth[doc][field]
            if right:
                predicted = true
            else:
                predicted = "n/a" if true == "" else true + "X"
            high = rng.random() < (0.90 if right else 0.15)
            rows.append([doc, field, predicted, "HIGH" if high else "LOW"])
        base = rng.lognormvariate(math.log(10.0), 0.25)
        latencies.append(round(base * load * (cfg["latency_factor"] if role == "candidate" else 1.0), 3))
    return rows, {"latencies_s": latencies, "failed_documents": 0}


def cmd_runs(args) -> int:
    truth = load_json(args.root / ".synth" / "truth.json")
    if truth is None:
        print("ERROR: run `synth.py data` first", file=sys.stderr)
        return 2
    out = args.root / "runs" / args.scenario
    for role in ("baseline", "candidate"):
        for repeat in range(1, args.repeats + 1):
            rows, extra = simulate(truth, args.scenario, role, repeat, args.seed, args.concurrency)
            run_dir = out / f"{role}_r{repeat}"
            run_dir.mkdir(parents=True, exist_ok=True)
            with (run_dir / "predictions.csv").open("w", newline="", encoding="utf-8") as fh:
                writer = csv.writer(fh, lineterminator="\n")
                writer.writerow(["FileName", "field", "predicted", "confidence"])
                writer.writerows(rows)
            meta = {"run_id": run_dir.name, "role": role, "repeat": repeat, "scenario": args.scenario,
                    "seed": args.seed, **extra, "simulation": SIMULATION_TAG}
            if not args.no_contract:
                meta["execution_contract"] = contract_for(args.scenario, role, args.concurrency)
            save_json(run_dir / "run.json", meta)
    note = " without an execution contract" if args.no_contract else f" (concurrency {args.concurrency})"
    print(f"wrote {2 * args.repeats} runs under {out}{note}")
    return 0


def cmd_scenarios(_args) -> int:
    for name, cfg in SCENARIOS.items():
        print(f"{name:16} {cfg['about']}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("data")
    d.add_argument("--root", type=Path, default=Path("."))
    d.set_defaults(fn=cmd_data)
    s = sub.add_parser("source")
    s.add_argument("--root", type=Path, default=Path("."))
    s.set_defaults(fn=cmd_source)
    r = sub.add_parser("runs")
    r.add_argument("--root", type=Path, default=Path("."))
    r.add_argument("--scenario", required=True, choices=sorted(SCENARIOS))
    r.add_argument("--repeats", type=int, default=3)
    r.add_argument("--seed", type=int, default=1)
    r.add_argument("--concurrency", type=int, default=1, help="workers of the harness; above 1 is load evidence")
    r.add_argument("--no-contract", action="store_true", help="write runs without an execution contract (legacy runs)")
    r.set_defaults(fn=cmd_runs)
    sc = sub.add_parser("scenarios")
    sc.set_defaults(fn=cmd_scenarios)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    banner()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
