"""Latency the honest way: per-stage tables, nearest-rank percentiles, the execution contract, and NOT_COMPARABLE.

SIMULATION. Ports of the repository's own rules, written out so they can be seen:
- ``nearest_rank`` / ``summarize_timing``: ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py
- comparability (six identity items, UNAVAILABLE beats FAIL): ocr_eval_workbench/.../catalog/comparability.py
- contract values a matrix run records: ocr_eval_mlflow/.../experiments/matrix.py (parallel, document_concurrency,
  request_timeout_s, max_retries)
- gates (p95 at most +25 percent against the worst baseline run, retry rate at most 5 percent): workspace gate text.

Production logs carry NO execution contract per job, so a table made from a log file is tagged UNAVAILABLE; a run
record carries its contract beside the numbers.

Exit codes: 0 comparable and gates pass (or a single table), 1 comparable and a gate fails, 3 NOT_COMPARABLE or
UNAVAILABLE (no delta is printed), 2 bad usage.
"""

from __future__ import annotations

import argparse
import sys
from math import ceil
from pathlib import Path
from statistics import mean, median, pstdev
from typing import Any, Iterable, Mapping

sys.path.insert(0, str(Path(__file__).resolve().parent))

import schema as S  # noqa: E402
from common import EXIT_FAIL, EXIT_INCONCLUSIVE, EXIT_OK, EXIT_USAGE, SIM_NOTICE, fmt_s, render, short_hash  # noqa: E402
from gen_logs import RUNS, Dataset, generate_run  # noqa: E402
from logio import filter_job, known_job_ids, load_records  # noqa: E402
from sources import add_source_args, load_source  # noqa: E402
from trace import summarise  # noqa: E402

STAGES = (
    ("queue_wait_s", "queue wait (worker_started.queue_wait_s)"),
    ("api_submit_s", "API submit call"),
    ("pipeline_s", "pipeline (pipeline_completed.duration_s)"),
    ("worker_s", "worker wall time"),
    ("worker_overhead_s", "worker overhead"),
    ("extraction_feature_s", "extraction feature"),
    ("validator_prefetch_s", "validator look-ahead"),
    ("confidence_feature_s", "confidence feature"),
    ("semaphore_wait_s", "semaphore wait, sum per job"),
    ("rate_wait_s", "rate-limiter wait, sum per job"),
    ("retry_delay_s", "retry delay, sum per job"),
)


def nearest_rank(values: Iterable[float], percentile: float) -> float:
    """Nearest-rank percentile: the value at index max(0, ceil(p/100 * n) - 1) of the sorted values (same body as the repository's)."""
    ordered = sorted(float(value) for value in values)
    if not ordered:
        return 0.0
    index = max(0, ceil(percentile / 100 * len(ordered)) - 1)
    return ordered[index]


def timing_family(values: Iterable[float]) -> dict[str, float]:
    """The repository's timing family: documents, mean, median, p90, p95, p99, max, std."""
    ordered = [float(v) for v in values]
    if not ordered:
        return {}
    return {"n": float(len(ordered)), "mean": mean(ordered), "median": median(ordered), "p90": nearest_rank(ordered, 90),
            "p95": nearest_rank(ordered, 95), "p99": nearest_rank(ordered, 99), "max": max(ordered),
            "std": pstdev(ordered) if len(ordered) > 1 else 0.0}


def p95_note(n: int) -> str | None:
    if n < S.MIN_DOCS_FOR_PERCENTILE:
        return f"n={n} < {S.MIN_DOCS_FOR_PERCENTILE}: ceil(0.95 * {n}) - 1 = {S.nearest_rank_index(n, 95)} is the last index, so p95 equals the maximum; directional only"
    return None


def job_values(data: Dataset, env: str = "dev") -> dict[str, list[float]]:
    """Per-job stage values taken from the logs through the trace summary. One value per job per stage."""
    recs = load_records(data.envs.get(env, []))
    values: dict[str, list[float]] = {key: [] for key, _ in STAGES}
    values["llm_call_s"] = []
    values["retries_per_job"] = []
    for jid in known_job_ids(recs):
        s = summarise(filter_job(recs, jid), jid)
        if s["pipeline_s"] is None:
            continue
        extraction = s["feature_s"].get(S.FEATURE_EXTRACTION)
        confidence = s["feature_s"].get(S.FEATURE_CONFIDENCE)
        row = {"queue_wait_s": s["queue_wait_s"], "api_submit_s": s["api_submit_s"], "pipeline_s": s["pipeline_s"], "worker_s": s["worker_s"],
               "worker_overhead_s": s["worker_overhead_s"], "extraction_feature_s": extraction,
               "validator_prefetch_s": s["prefetch"]["dur"] if s["prefetch"] else None, "confidence_feature_s": confidence,
               "semaphore_wait_s": sum(r["sem_sum"] for r in s["llm"].values()), "rate_wait_s": sum(r["rate_sum"] for r in s["llm"].values()),
               "retry_delay_s": sum(r["retry_delay_sum"] for r in s["llm"].values())}
        for key, value in row.items():
            if value is not None:
                values[key].append(float(value))
        values["retries_per_job"].append(float(len(s["retries"])))
        values["llm_call_s"].extend(e["dur"] for e in s["events"] if e["name"] == "llm_call_completed" and e["status"] == "success")
    return values


def stage_table(values: Mapping[str, list[float]]) -> tuple[str, list[str]]:
    rows, notes = [], []
    labels = dict(STAGES)
    labels["llm_call_s"] = "model call duration_s (final attempt), per call"
    for key in [k for k, _ in STAGES] + ["llm_call_s"]:
        fam = timing_family(values.get(key, []))
        if not fam:
            continue
        rows.append([labels[key], int(fam["n"]), fmt_s(fam["mean"]), fmt_s(fam["median"]), fmt_s(fam["p90"]), fmt_s(fam["p95"]), fmt_s(fam["p99"]), fmt_s(fam["max"])])
        if fam["n"] < S.MIN_DOCS_FOR_PERCENTILE and key == "pipeline_s":
            notes.append(p95_note(int(fam["n"])) or "")
    return render(["stage", "n", "mean", "median", "p90", "p95", "p99", "max"], rows, "lrrrrrrr"), [n for n in notes if n]


# ------------------------------------------------------------------------------------------------- contract and comparability
def contract_hash(contract: Mapping[str, Any] | None) -> str | None:
    """Missing contract or a missing key is never comparable, so it has no hash."""
    if not contract or any(key not in contract or contract[key] in (None, "") for key in S.CONTRACT_KEYS):
        return None
    return short_hash({key: contract[key] for key in S.CONTRACT_KEYS})


def run_context(cfg: Mapping[str, Any]) -> dict[str, Any]:
    ident = dict(cfg["identity"])
    ident["execution_contract_hash"] = contract_hash(cfg.get("contract"))
    return ident


def compare_pair_context(left: Mapping[str, Any], right: Mapping[str, Any]) -> dict[str, Any]:
    """Port of comparability.compare_pair_context: UNAVAILABLE if any item is missing, else NOT_COMPARABLE if any differs, else PASS."""
    checks: dict[str, str] = {}
    mismatches: list[str] = []
    for name in S.COMPARABILITY_ITEMS:
        a, b = left.get(name), right.get(name)
        if a is None or b is None or a == "" or b == "":
            checks[name] = "UNAVAILABLE"
            mismatches.append(f"{name} unavailable")
        elif a == b:
            checks[name] = "PASS"
        else:
            checks[name] = "FAIL"
            mismatches.append(f"{name} mismatch")
    checks["identity_scope"] = "PASS" if checks.get("form") == "PASS" and checks.get("dataset_release") == "PASS" else "FAIL"
    if any(v == "UNAVAILABLE" for v in checks.values()):
        status = "UNAVAILABLE"
    elif any(v == "FAIL" for v in checks.values()):
        status = "NOT_COMPARABLE"
    else:
        status = "PASS"
    return {"status": status, "checks": checks, "mismatches": mismatches}


def run_metrics(name: str) -> dict[str, Any]:
    cfg = RUNS[name]
    data = generate_run(name)
    recs = load_records(data.envs["dev"])
    totals, retried = [], 0
    for jid in known_job_ids(recs):
        s = summarise(filter_job(recs, jid), jid)
        if s["pipeline_s"] is None:
            continue
        totals.append(s["pipeline_s"])
        retried += 1 if s["retries"] else 0
    fam = timing_family(totals)
    return {"name": name, "note": cfg["note"], "n": len(totals), "family": fam, "docs_with_retry": retried, "contract": cfg["contract"],
            "context": run_context(cfg)}


def compare_runs(base: str, cand: str) -> dict[str, Any]:
    b, c = run_metrics(base), run_metrics(cand)
    cmp_ = compare_pair_context(b["context"], c["context"])
    out: dict[str, Any] = {"base": b, "cand": c, "comparability": cmp_, "verdict": cmp_["status"], "gates": None, "delta": None, "warnings": []}
    for run in (b, c):
        note = p95_note(run["n"])
        if note:
            out["warnings"].append(f"{run['name']}: {note}")
    if cmp_["status"] == "PASS":
        base_p95, cand_p95 = b["family"]["p95"], c["family"]["p95"]
        change = (cand_p95 - base_p95) / base_p95
        retry_rate = c["docs_with_retry"] / c["n"]
        out["delta"] = {"base_p95": base_p95, "cand_p95": cand_p95, "change": change,
                        "base_mean": b["family"]["mean"], "cand_mean": c["family"]["mean"]}
        out["gates"] = {"p95": change <= S.GATE_P95_MAX_INCREASE, "retry": retry_rate <= S.GATE_RETRY_RATE_MAX, "retry_rate": retry_rate}
    return out


def fmt_contract(contract: Mapping[str, Any] | None) -> str:
    if not contract:
        return "not recorded"
    return ", ".join(f"{key}={contract.get(key, 'MISSING')}" for key in S.CONTRACT_KEYS)


def render_compare(result: Mapping[str, Any]) -> str:
    b, c = result["base"], result["cand"]
    out = [f"LATENCY COMPARISON\n{SIM_NOTICE}",
           f"baseline : {b['name']} ({b['note']}); n={b['n']}; contract: {fmt_contract(b['contract'])}; contract hash {b['context']['execution_contract_hash'] or 'none'}",
           f"candidate: {c['name']} ({c['note']}); n={c['n']}; contract: {fmt_contract(c['contract'])}; contract hash {c['context']['execution_contract_hash'] or 'none'}",
           "", "comparability (six identity items, then the scope check):",
           render(["item", "result"], [[k, v] for k, v in result["comparability"]["checks"].items()]),
           "", "per run, descriptive only (latency.total = pipeline_completed.duration_s per document, a simplification of the demo):"]
    rows = []
    for run in (b, c):
        f = run["family"]
        rows.append([run["name"], run["n"], fmt_s(f["mean"]), fmt_s(f["median"]), fmt_s(f["p95"]), fmt_s(f["max"]),
                     f"{run['docs_with_retry']}/{run['n']}"])
    out.append(render(["run", "n", "mean", "median", "p95", "max", "docs with retry"], rows, "lrrrrrr"))
    out.append("")
    verdict = result["verdict"]
    if verdict == "PASS":
        d, g = result["delta"], result["gates"]
        out.append(f"VERDICT: PASS. The setups are identical, so a delta may be printed, with the contract beside it.")
        out.append(f"p95: {d['base_p95']:.2f} -> {d['cand_p95']:.2f} s ({100 * d['change']:+.0f}%); mean: {d['base_mean']:.2f} -> {d['cand_mean']:.2f} s")
        out.append(f"gate p95 at most +{int(100 * S.GATE_P95_MAX_INCREASE)}% against the baseline: {'PASS' if g['p95'] else 'FAIL'}")
        out.append(f"gate retry rate (documents with a retry) at most {int(100 * S.GATE_RETRY_RATE_MAX)}%: {'PASS' if g['retry'] else 'FAIL'} "
                   f"({100 * g['retry_rate']:.0f}%)")
    else:
        why = "; ".join(result["comparability"]["mismatches"])
        out.append(f"VERDICT: {verdict} ({why}). No delta is printed: report 'not comparable' (or 'cannot compare: the contract was not recorded'), not a number.")
        if verdict == "NOT_COMPARABLE":
            out.append("The honest next step is to rerun the candidate under the baseline's setup in the same session; read this run as load evidence.")
    for w in result["warnings"]:
        out.append(f"WARNING {w}")
    return "\n".join(out)


def compare_exit(result: Mapping[str, Any]) -> int:
    if result["verdict"] != "PASS":
        return EXIT_INCONCLUSIVE
    g = result["gates"]
    return EXIT_OK if g["p95"] and g["retry"] else EXIT_FAIL


# ------------------------------------------------------------------------------------------------- p95 illustration
def render_p95(values: list[float], swap: tuple[float, float] | None = None) -> str:
    def block(vals: list[float], title: str) -> list[str]:
        ordered = sorted(vals)
        n = len(ordered)
        rank = ceil(0.95 * n)
        idx = S.nearest_rank_index(n, 95)
        lines = [title, f"  sorted: {', '.join(f'{v:g}' for v in ordered)}",
                 f"  n={n}  ceil(0.95 * n)={rank}  index={idx}  p95={nearest_rank(ordered, 95):g}  max={max(ordered):g}  mean={mean(ordered):.1f}"]
        note = p95_note(n)
        if note:
            lines.append(f"  WARNING {note}")
        return lines

    out = [f"NEAREST-RANK p95 (the repository's formula)\n{SIM_NOTICE}"] + block(values, "values as given (ILLUSTRATIVE seconds):")
    if swap:
        old, new = swap
        changed = [new if v == old else v for v in values]
        out += [""] + block(changed, f"same documents, {old:g} replaced by {new:g} (no change in code):")
        out.append(f"p95 moved from {nearest_rank(values, 95):g} to {nearest_rank(changed, 95):g}: a gate on this number is noise")
    out += ["", "which value is p95, by n:"]
    out.append(render(["n", "ceil(0.95 * n)", "index", "which value"], [[n, ceil(0.95 * n), S.nearest_rank_index(n, 95),
                                                                         "the largest" if S.nearest_rank_index(n, 95) == n - 1 else f"{n - S.nearest_rank_index(n, 95) - 1} below the largest"]
                                                                        for n in (5, 10, 19, 20, 100)], "rrrl"))
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 ok/PASS, 1 gate fails, 3 NOT_COMPARABLE or UNAVAILABLE, 2 bad usage.")
    sub = parser.add_subparsers(dest="mode", required=True)
    p_runs = sub.add_parser("runs", help="list the simulated runs and their contract tags")
    p_stages = sub.add_parser("stages", help="per-stage table over the jobs of a scenario or a run")
    add_source_args(p_stages)
    p_stages.add_argument("--run", help="a simulated run instead of a scenario: " + ", ".join(RUNS))
    p_stages.add_argument("--env", default="dev")
    p_cmp = sub.add_parser("compare", help="compare two runs: verdict first, delta only if comparable")
    p_cmp.add_argument("--base", required=True)
    p_cmp.add_argument("--cand", required=True)
    p_p95 = sub.add_parser("p95", help="the nearest-rank illustration")
    p_p95.add_argument("--values", type=float, nargs="+", required=True)
    p_p95.add_argument("--swap", type=float, nargs=2, metavar=("OLD", "NEW"), help="replace one value and show the p95 move")
    args = parser.parse_args(argv)
    if args.mode == "runs":
        print(f"SIMULATED RUNS\n{SIM_NOTICE}")
        print(render(["run", "n", "contract", "note"], [[k, v["n"], fmt_contract(v["contract"]), v["note"]] for k, v in RUNS.items()]))
        return EXIT_OK
    if args.mode == "p95":
        print(render_p95(args.values, tuple(args.swap) if args.swap else None))
        return EXIT_OK
    if args.mode == "compare":
        for name in (args.base, args.cand):
            if name not in RUNS:
                print(f"error: unknown run {name!r}; choose one of: {', '.join(RUNS)}")
                return EXIT_USAGE
        result = compare_runs(args.base, args.cand)
        print(render_compare(result))
        return compare_exit(result)
    # stages
    try:
        if args.run:
            if args.run not in RUNS:
                raise ValueError(f"unknown run {args.run!r}; choose one of: {', '.join(RUNS)}")
            data, label, contract = generate_run(args.run), f"run {args.run}", RUNS[args.run]["contract"]
        else:
            data, label, contract = load_source(args.scenario, args.logs, args.seed), f"scenario {args.scenario or args.logs}", None
    except ValueError as exc:
        print(f"error: {exc}")
        return EXIT_USAGE
    table, notes = stage_table(job_values(data, args.env))
    print(f"STAGE LATENCY, {label}\n{SIM_NOTICE}")
    print(f"execution contract: {fmt_contract(contract) if args.run else 'UNAVAILABLE (production logs carry no execution contract per job)'}")
    print(table)
    for n in notes:
        print(f"WARNING {n}")
    print("note: model-call duration_s includes both waits and covers the final attempt only; the caller's own wait is not logged.")
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
