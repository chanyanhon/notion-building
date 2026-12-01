#!/usr/bin/env python3
"""Post-deployment regression gate (SIMULATION of the release agent's G6 rule).

The rule, quoted from the release agent (the kit scripts behind it are local and were not read):
  UAT cells are classed stable-correct (3 of 3 repeats correct), stable-wrong (0 of 3) or unstable.
  d_AA = largest pairwise disagreement between the UAT repeats, per form.
  d_PU = mean disagreement between production post and the UAT runs.
  PASS when d_PU <= d_AA + max(1 percentage point, 2 cells), AND no BU-confirmed field moves from
  stable-correct to wrong, AND stable-correct to wrong flips do not exceed
  ceil(d_AA x number of stable cells).
READING (the agent text does not define the unit): d is a FRACTION OF COMPARED CELLS, so '2 cells'
is 2 / n and '1 percentage point' is 1/100. 'Stable cells' is read as stable-correct plus
stable-wrong (not unstable). All arithmetic is done with exact fractions.
Cells are synthetic tokens: 'ok' is correct, anything else is a wrong reading ('w1' and 'w2' are
different wrong readings, so they also count as a disagreement).
Only documents WITH three UAT repeats decide pass or fail (the agent's accepted limitation).
Documents without repeats: a difference is reported as 'cannot tell run-to-run variation from a
change'; it is neither regression nor pass. Fewer than 3 UAT repeats: undecided.
The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK
RECOMMENDED); it is not that verdict and not approval.

Exit codes: 0 PASS, 1 FAIL, 2 bad usage, 3 undecided (fewer than 3 UAT repeats).
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction
from typing import Any

from common import DemoError, EXIT_FAIL, EXIT_OK, EXIT_UNDECIDED, EXIT_USAGE, SIMULATION_NOTE

OK = "ok"
CONFIRMED_CELLS = 40  # cells 0..39 of every form are BU-confirmed fields (SIMULATION)


def ceil_div(a: int, b: int) -> int:
    return -(-a // b)


def pct(x: Fraction) -> str:
    return f"{float(x * 100):.2f}"


# --- synthetic data ------------------------------------------------------------------------

def make_form(n: int = 400, uat_overrides: dict[int, list[str]] | None = None,
              prod_overrides: dict[int, str] | None = None, repeats: int = 3,
              unrepeated_cells: int = 160, unrepeated_prod_wrong: int = 0) -> dict[str, Any]:
    return {"n": n, "repeats": repeats, "uat_overrides": uat_overrides or {},
            "prod_overrides": prod_overrides or {}, "unrepeated_cells": unrepeated_cells,
            "unrepeated_prod_wrong": unrepeated_prod_wrong}


def scenarios() -> dict[str, dict[str, Any]]:
    quiet_uat = {c: [OK, OK, "w1"] for c in range(100, 106)}  # 6 unstable cells: d_AA = 6 cells
    quiet_prod = {**{c: "w1" for c in range(100, 103)}, **{c: "w2" for c in range(200, 206)}}
    return {
        "pass": {"note": "d_AA 6 cells, d_PU 9 cells, 6 flips: every clause holds, two of them on the boundary.",
                 "forms": {"form_a": make_form(uat_overrides=quiet_uat, prod_overrides=quiet_prod),
                           "form_b": make_form(n=200, unrepeated_cells=0)}},
        "confirmed_flip": {"note": "Aggregate numbers look calm, but one BU-confirmed field went from correct to wrong.",
                           "forms": {"form_a": make_form(uat_overrides=quiet_uat, prod_overrides={7: "w3"})}},
        "drift": {"note": "Production reads 40 stable cells wrong that UAT reads right three times out of three.",
                  "forms": {"form_a": make_form(uat_overrides=quiet_uat,
                                                prod_overrides={c: "w2" for c in range(200, 240)})}},
        "lenient_noise": {"note": "Noisy UAT repeats widen the band: 20 stable cells flip to wrong and the gate still passes.",
                          "forms": {"form_a": make_form(uat_overrides={c: [OK, OK, "w1"] for c in range(100, 160)},
                                                        prod_overrides={c: "w2" for c in range(200, 220)})}},
        "no_repeats_signal": {"note": "A difference only on documents without repeats: the gate cannot tell noise from a change.",
                              "forms": {"form_a": make_form(uat_overrides=quiet_uat, prod_overrides={},
                                                            unrepeated_prod_wrong=12)}},
        "two_repeats": {"note": "Only two UAT repeats exist: the noise band cannot be measured.",
                        "forms": {"form_a": make_form(uat_overrides=quiet_uat, prod_overrides=quiet_prod, repeats=2)}},
    }


# --- the rule ------------------------------------------------------------------------------

def evaluate_form(form: dict[str, Any]) -> dict[str, Any]:
    n, runs = form["n"], form["repeats"]
    if runs < 3:
        return {"verdict": "UNDECIDED", "n": n, "repeats": runs,
                "reason": f"{runs} UAT repeat(s): fewer than 3, the noise band cannot be measured"}
    uat = [[OK] * n for _ in range(runs)]
    for cell, tokens in form["uat_overrides"].items():
        for r in range(runs):
            uat[r][cell] = tokens[r]
    prod = [OK] * n
    for cell, token in form["prod_overrides"].items():
        prod[cell] = token

    pair_diffs = [sum(1 for i in range(n) if uat[a][i] != uat[b][i]) for a in range(runs) for b in range(a + 1, runs)]
    d_aa_cells = max(pair_diffs)
    prod_diffs = [sum(1 for i in range(n) if prod[i] != uat[r][i]) for r in range(runs)]
    d_aa = Fraction(d_aa_cells, n)
    d_pu = Fraction(sum(prod_diffs), runs * n)
    allowance = d_aa + max(Fraction(1, 100), Fraction(2, n))

    stable_correct = [i for i in range(n) if all(uat[r][i] == OK for r in range(runs))]
    stable_wrong = [i for i in range(n) if all(uat[r][i] != OK for r in range(runs))]
    unstable = n - len(stable_correct) - len(stable_wrong)
    stable = len(stable_correct) + len(stable_wrong)
    flips = [i for i in stable_correct if prod[i] != OK]
    confirmed_flips = [i for i in flips if i < CONFIRMED_CELLS]
    flip_limit = ceil_div(d_aa_cells * stable, n)

    clauses = {
        "1 d_PU <= d_AA + max(1 pp, 2 cells)": d_pu <= allowance,
        "2 no confirmed field correct -> wrong": not confirmed_flips,
        "3 flips <= ceil(d_AA x stable cells)": len(flips) <= flip_limit,
    }
    return {"verdict": "PASS" if all(clauses.values()) else "FAIL", "n": n, "repeats": runs,
            "d_aa_cells": d_aa_cells, "d_aa": d_aa, "prod_diffs": prod_diffs, "d_pu": d_pu,
            "allowance": allowance, "stable": stable, "stable_correct": len(stable_correct),
            "stable_wrong": len(stable_wrong), "unstable": unstable, "flips": len(flips),
            "flip_limit": flip_limit, "confirmed_flips": confirmed_flips, "clauses": clauses,
            "cannot_tell": form["unrepeated_prod_wrong"], "unrepeated_cells": form["unrepeated_cells"]}


def worked_example(n: int, daa_cells: int, dpu_cells: float, stable: int) -> dict[str, Any]:
    """Arithmetic of the page 5 example from counts only (ILLUSTRATIVE inputs)."""
    d_aa = Fraction(daa_cells, n)
    d_pu = Fraction(dpu_cells).limit_denominator(1000) / n
    allowance = d_aa + max(Fraction(1, 100), Fraction(2, n))
    return {"d_aa": d_aa, "d_pu": d_pu, "allowance": allowance, "flip_limit": ceil_div(daa_cells * stable, n),
            "clause1": d_pu <= allowance}


# --- output --------------------------------------------------------------------------------

def print_form(name: str, r: dict[str, Any]) -> None:
    print(f"{name}: {r['n']} compared cells, {r['repeats']} UAT repeats")
    if r["verdict"] == "UNDECIDED":
        print(f"  UNDECIDED: {r['reason']}")
        return
    print(f"  d_AA = {pct(r['d_aa'])} % ({r['d_aa_cells']} of {r['n']} cells, largest pairwise disagreement)")
    print(f"  d_PU = {pct(r['d_pu'])} % (mean of {r['prod_diffs']} differing cells vs the UAT runs)")
    print(f"  allowance = d_AA + max(1 pp, 2 cells = {pct(Fraction(2, r['n']))} %) = {pct(r['allowance'])} %")
    print(f"  UAT cells: stable-correct {r['stable_correct']}, stable-wrong {r['stable_wrong']}, unstable {r['unstable']} "
          f"(stable cells {r['stable']})")
    print(f"  flips stable-correct -> wrong: {r['flips']} (limit ceil(d_AA x {r['stable']}) = {r['flip_limit']}); "
          f"confirmed-field flips: {len(r['confirmed_flips'])}")
    for clause, ok in r["clauses"].items():
        print(f"    clause {clause}: {'holds' if ok else 'FAILS'}")
    if r["confirmed_flips"]:
        print("  RECHECK: send that document twice more to production before any rollback discussion (agent rule)")
    if r["cannot_tell"]:
        print(f"  documents without repeats: {r['cannot_tell']} of {r['unrepeated_cells']} cells differ from UAT: "
              "cannot tell run-to-run variation from a change (neither regression nor pass)")
    print(f"  {name} gate: {r['verdict']}")


def run_scenario(name: str) -> int:
    table = scenarios()
    if name not in table:
        raise DemoError(f"unknown scenario '{name}' (choose from: {', '.join(table)})")
    sc = table[name]
    print(f"GATE scenario {name} (SIMULATION: values are invented)")
    print(f"note: {sc['note']}")
    results = {form: evaluate_form(data) for form, data in sc["forms"].items()}
    for form, r in results.items():
        print_form(form, r)
    verdicts = {r["verdict"] for r in results.values()}
    overall = "UNDECIDED" if "UNDECIDED" in verdicts else ("FAIL" if "FAIL" in verdicts else "PASS")
    print(f"GATE RESULT: {overall}")
    print("The gate result is evidence for the user's verdict (PASS, PASS WITH OPEN ITEMS, ROLLBACK RECOMMENDED); it is not approval.")
    return {"PASS": EXIT_OK, "FAIL": EXIT_FAIL, "UNDECIDED": EXIT_UNDECIDED}[overall]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 PASS, 1 FAIL, 2 bad usage, 3 undecided.")
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("run", help="evaluate a synthetic scenario")
    s.add_argument("--scenario", default="pass")
    sub.add_parser("list", help="list scenarios")
    w = sub.add_parser("worked-example", help="the arithmetic of the page 5 example from counts (ILLUSTRATIVE)")
    w.add_argument("--cells", type=int, default=400)
    w.add_argument("--daa-cells", type=int, default=6)
    w.add_argument("--dpu-cells", type=float, default=9)
    w.add_argument("--stable", type=int, default=390)
    args = parser.parse_args(argv)
    try:
        if args.command == "list":
            for name, sc in scenarios().items():
                print(f"{name:<18} {sc['note']}")
            return EXIT_OK
        if args.command == "worked-example":
            if args.cells <= 0:
                raise DemoError("--cells must be positive")
            r = worked_example(args.cells, args.daa_cells, args.dpu_cells, args.stable)
            print("WORKED EXAMPLE from counts (ILLUSTRATIVE inputs, as in the page 5 example)")
            print(f"  d_AA = {args.daa_cells}/{args.cells} = {pct(r['d_aa'])} %")
            print(f"  d_PU = {args.dpu_cells:g}/{args.cells} = {pct(r['d_pu'])} %")
            print(f"  allowance = {pct(r['d_aa'])} + max(1.00, {pct(Fraction(2, args.cells))}) = {pct(r['allowance'])} %")
            print(f"  clause 1 (d_PU <= allowance): {'holds' if r['clause1'] else 'FAILS'}")
            print(f"  flip limit = ceil(d_AA x {args.stable}) = {r['flip_limit']}")
            print("  definitions: stable cells = cells that do not change between repeats; with d_AA = 6 cells, "
                  "at most 9 cells can be unstable.")
            return EXIT_OK
        return run_scenario(args.scenario)
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
