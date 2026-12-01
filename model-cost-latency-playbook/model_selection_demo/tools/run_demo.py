#!/usr/bin/env python3
"""Entry point of the model selection demo. SIMULATION: invented models M1..M6, real rules.

Subcommands (run from the demo root):

  catalogue                       the invented models and their classes
  route    --model ID [--effort]  which family and parameters one model id gets (use --stale for the stale table)
  audit    [--stale]              config test: does every reasoning-capable model route to the reasoning family
  calc     --form F --primary M3:low --validator M5:low ...   calls, cost and latency of a profile
  screen   [--specs ...] | --effort M5   validator-only screening with stability over repeats
  pair     --primary M3:low --validators ...   offline pairing prediction (--check compares with full arms)
  select   --baseline M6 --candidates ...      gates, four-axis scorecard, Pareto view
  ab       --candidate M5:low | --noise        A/B with seeded repeats, A/A noise, verdict
  decision                         a decision record filled from the select run
  contract [--scenario NAME]      execution-contract tagging and comparability verdicts
  p95      [--ranks|--sweep|--limits]          nearest-rank p95 and the queue simulation
  failures SCENARIO               unknown_family | primary_outage | truncation | retry | stale_cache | bbox_skip

Exit codes: 0 ok / PASS / comparable, 1 FAIL / NOT_COMPARABLE / BLOCKED / no candidate passes, 2 bad usage,
3 INCONCLUSIVE / UNAVAILABLE.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import report as RP  # noqa: E402
import routing as R  # noqa: E402
from common import EXIT_FAIL, EXIT_INCONCLUSIVE, EXIT_OK, EXIT_USAGE, banner, pct, render  # noqa: E402

DEFAULT_PRIMARY = "M3:low"
DEFAULT_BASELINE = "M6"
DEFAULT_CANDIDATES = ["M1", "M2:low", "M3:low", "M4:low", "M5:low"]
FAILURE_SCENARIOS = ("unknown_family", "primary_outage", "truncation", "retry", "stale_cache", "bbox_skip")


def prefixes_for(stale: bool):
    return (R.STALE_REASONING_PREFIXES, "STALE (rz missing)") if stale else (R.REASONING_PREFIXES, "current")


def cmd_catalogue(args) -> int:
    print(RP.catalogue_report())
    return EXIT_OK


def cmd_route(args) -> int:
    prefixes, _ = prefixes_for(args.stale)
    try:
        print(RP.routing_report(args.model, args.effort, prefixes, args.temperature))
    except ValueError as exc:
        print(f"error: {exc}")
        return EXIT_USAGE
    return EXIT_OK


def cmd_audit(args) -> int:
    prefixes, name = prefixes_for(args.stale)
    print(RP.audit_report(prefixes, f"Routing audit against the {name} prefix table"))
    from failures import routing_audit
    return EXIT_FAIL if any(r[3] != "ok" for r in routing_audit(prefixes)) else EXIT_OK


def cmd_calc(args) -> int:
    from arms import make_profile
    from pipeline_calc import expectation
    prefixes, name = prefixes_for(args.stale)
    try:
        profile = make_profile(args.form, args.primary, args.validator, args.secondary, args.secondary_validator, args.bbox)
        exp = expectation(profile, prefixes, n_docs=args.docs, rpm=args.rpm)
    except (KeyError, ValueError) as exc:
        print(f"error: {exc}")
        return EXIT_USAGE
    print(RP.calc_report(exp, profile, name, args.rpm))
    return EXIT_OK


def parse_repeats_for(items):
    out = {}
    for item in items or []:
        label, _, n = item.partition("=")
        out[label.upper()] = int(n)
    return out


def cmd_screen(args) -> int:
    from screening import DEFAULT_SPECS, effort_rule, layout_note, screen_all, screen_effort
    prefixes, _ = prefixes_for(args.stale)
    try:
        if args.effort:
            rows = screen_effort(args.effort.upper(), args.docs, args.repeats, prefixes)
            print(RP.screen_report(rows, f"Effort screening of {args.effort.upper()} (validator-only, {args.docs} documents)",
                                   effort_rule(rows)))
        else:
            rows = screen_all(args.specs or list(DEFAULT_SPECS), args.docs, args.repeats, parse_repeats_for(args.repeats_for), prefixes)
            print(RP.screen_report(rows, f"Validator-only screening: {args.docs} documents, {args.repeats} repeats ({layout_note()})"))
    except (KeyError, ValueError) as exc:
        print(f"error: {exc}")
        return EXIT_USAGE
    return EXIT_OK


def cmd_pair(args) -> int:
    from pairing import FULL_ARM_SEEDS, full_arm_low_rates, pooled, pooled_full_arm, predict
    analyses = {v: pooled(predict(args.primary, v, args.docs)) for v in args.validators}
    checks = None
    if args.check:
        checks = {}
        for v in args.validators:
            checks[v] = {"low_rates": full_arm_low_rates(args.primary, v, args.docs, FULL_ARM_SEEDS),
                         "pooled": pooled_full_arm(args.primary, v, args.docs, FULL_ARM_SEEDS)["low_rate"], "tolerance": 0.005}
    print(RP.pairing_report(args.validators, analyses, args.primary, args.docs, checks))
    return EXIT_OK


def run_select(args):
    from selection import evaluate
    return evaluate(args.form, args.primary, args.baseline, args.candidates, args.docs, args.repeats)


def cmd_select(args) -> int:
    try:
        ev = run_select(args)
    except (KeyError, ValueError) as exc:
        print(f"error: {exc}")
        return EXIT_USAGE
    print(RP.select_report(ev))
    return EXIT_OK if any(r["verdict"] == "PASS" for r in ev.candidates.values()) else EXIT_FAIL


def cmd_decision(args) -> int:
    ev = run_select(args)
    front = [s for s, r in ev.candidates.items() if r["verdict"] == "PASS" and not ev.dominated_by[s]]
    chosen = min(front, key=lambda s: ev.candidates[s]["pooled"]["low_rate"]) if front else None
    print(RP.decision_record(ev, chosen))
    return EXIT_OK if chosen else EXIT_FAIL


def cmd_ab(args) -> int:
    import ab_noise as AB
    from ab_noise import INCONCLUSIVE
    try:
        if args.noise:
            print(RP.noise_report(AB.aa_noise(args.form, args.primary, args.baseline, args.repeats, args.docs), args.form,
                                  args.primary, args.baseline))
            return EXIT_OK
        candidate = args.candidate or args.baseline
        result = AB.run_ab(args.form, args.primary, args.baseline, candidate, repeats=args.repeats, n_docs=args.docs,
                           target=args.target)
    except (KeyError, ValueError) as exc:
        print(f"error: {exc}")
        return EXIT_USAGE
    if candidate == args.baseline:
        result.warnings.append("candidate equals baseline: this is an A/A check, a change that is not a change must not PASS")
    print(RP.ab_report(result, args.baseline, candidate))
    return {"PASS": EXIT_OK, "FAIL": EXIT_FAIL, INCONCLUSIVE: EXIT_INCONCLUSIVE}[result.verdict]


def cmd_contract(args) -> int:
    import contract as C
    scen = C.scenarios()
    if args.scenario and args.scenario not in scen:
        print(f"error: unknown scenario {args.scenario!r}; choose one of {', '.join(scen)}")
        return EXIT_USAGE
    print(RP.contract_header())
    worst = 0
    for name in ([args.scenario] if args.scenario else list(scen)):
        print()
        print(RP.contract_report(name, scen[name]))
        status = C.compare_pair_context(scen[name]["left"], scen[name]["right"])["status"]
        worst = max(worst, C.exit_code_for(status)) if args.scenario else 0
    return worst


def cmd_p95(args) -> int:
    from p95 import simulate_queue, sweep_in_flight, ceiling_docs_per_minute
    show_all = not (args.ranks or args.sweep or args.limits)
    parts = []
    if args.ranks or show_all:
        parts.append(RP.ranks_report())
    if args.sweep or show_all:
        res = sweep_in_flight([1, 2, 4, 8, 16], args.calls, args.call_mean, args.call_sd, args.rpm, args.slots)
        parts.append(RP.queue_report(f"Same call latency, more documents in flight (burst arrival; {args.calls} calls per document, "
                                     f"call mean {args.call_mean:.0f} s, rpm {args.rpm:.0f}, {args.slots} slots, 4 calls per document at a time)",
                                     res, "n_docs", "In flight"))
    if args.limits or show_all:
        base = dict(n_docs=24, calls_per_doc=args.calls, call_mean_s=args.call_mean, call_sd_s=args.call_sd)
        variants = [("defaults (rpm 60, 5 slots)", simulate_queue(**base)),
                    ("10 slots (rpm 60)", simulate_queue(**base, slots=10)),
                    ("rpm 600 (5 slots)", simulate_queue(**base, rpm=600)),
                    ("rpm 600 and 10 slots", simulate_queue(**base, rpm=600, slots=10))]
        rows = [[name, f"{r.p95_s:.1f}", f"{r.mean_limiter_wait_s:.2f}", f"{r.mean_semaphore_wait_s:.2f}", f"{r.docs_per_minute:.2f}"]
                for name, r in variants]
        ceil = ceiling_docs_per_minute(args.calls, 60)
        parts.append("\n".join([banner(f"Which limit binds? 24 documents in a burst, {args.calls} calls each"), "",
                                render(["Setting", "Doc p95 s", "Limiter wait s", "Semaphore wait s", "Docs/min"], rows, "lrrrr"), "",
                                f"limiter-only ceiling at rpm 60: {ceil:.2f} documents/min for {args.calls} calls per document (after the 60-call burst)",
                                "the slot limit gives (slots x 60 / call mean) calls/min; the lower of the two ceilings binds"]))
    print("\n\n".join(parts))
    return EXIT_OK


def cmd_failures(args) -> int:
    import failures as F
    name = args.scenario
    if name == "unknown_family":
        d = F.unknown_family(args.docs, args.repeats)
        print(RP.routing_report("rz-m5", "low", R.REASONING_PREFIXES).replace("Routing of", "CURRENT table, routing of"))
        print()
        print(RP.routing_report("rz-m5", "low", R.STALE_REASONING_PREFIXES).replace("Routing of", "STALE table, routing of"))
        print()
        print(RP.screen_report([d["current"], d["stale"]], "M5 labelled 'low': what the two tables actually ran",
                               "Row 1: effort low sent. Row 2: the SAME spec 'M5:low' under the stale table: effort NOT sent, provider default ran."))
        print()
        print("log probe: intended effort 'low'; events from the stale run:")
        for line in d["detections"]:
            print(f"  DETECTED: {line}")
        print()
        print(RP.audit_report(R.STALE_REASONING_PREFIXES, "Config test against the stale table"))
        return EXIT_OK
    if name == "primary_outage":
        status = 0
        for title, kept in (("provider strips images (all primary fields empty)", 0), ("proxy guard, lane B fallback keeps 6 fields", 6)):
            d = F.primary_outage(0.4, kept, args.docs)
            h, s = d["healthy"], d["sick"]
            rows = [[k, pct(h[k], 1), pct(s[k], 1)] for k in ("accuracy", "validator_accuracy", "low_rate", "high_precision", "escaped_high_wrong")]
            rows.append(["failed documents reported", h["failed_docs"], s["failed_docs"]])
            print(banner(f"Primary outage: {title}: {d['bad_docs']} of {d['n_docs']} documents"))
            print()
            print(render(["Metric", "Healthy arm", "Outage arm"], rows, "lrr"))
            print(f"documents below {F.MIN_PRIMARY_FIELDS} non-empty primary fields: {len(d['below_minimum'])} (first: {d['below_minimum'][:3]})")
            print(f"error list: empty; documents reported failed: {d['docs_failed_reported']}; status by the field-count check: {d['status']}")
            print("rule: a condition is BLOCKED (never scored as zero) when the provider strips images or the response is truncated")
            print()
            status = EXIT_FAIL if d["status"] == "BLOCKED" else status
        return status
    if name == "truncation":
        specs = ["M2:high", "M3:medium", "M4:medium", "M4:high", "M5:high"]
        unscaled = {"low": 8_000, "medium": 8_000, "high": 8_000}
        rows = []
        for a, b in zip(F.truncation_rates(specs, None), F.truncation_rates(specs, unscaled)):
            rows.append([a["spec"], a["reasoning_mean"], a["budget"], f"{a['truncated']}/{a['calls']}", b["budget"],
                         f"{b['truncated']}/{b['calls']}", a["retries"] + b["retries"]])
        print(banner("Truncation: hidden reasoning tokens + output tokens against the completion budget"))
        print()
        print(render(["Spec", "Reasoning mean", "Real budget", "Truncated", "Unscaled budget", "Truncated", "Retries"], rows, "lrrrrrr"))
        print("a truncated call raises (finish_reason length) and is NOT retried: the retry column stays 0")
        eff = F.truncation_effect(unscaled, args.docs)
        print()
        print(render(["Arm (validator M4:high)", "LOW rate", "Validator accuracy", "Failed documents"],
                     [["real budgets", pct(eff["ok"]["low_rate"], 1), pct(eff["ok"]["validator_accuracy"], 1), eff["ok"]["failed_docs"]],
                      ["budget 8000 for every effort", pct(eff["small"]["low_rate"], 1), pct(eff["small"]["validator_accuracy"], 1),
                       eff["small"]["failed_docs"]]], "lrrr"))
        return EXIT_OK
    if name == "retry":
        rows = [[r["case"], r["attempts"], r["retries"], r["final"], "yes" if r["immediate"] else "no",
                 ", ".join(f"{d:.2f}" for d in r["delays"]) or "-"] for r in F.retry_table()]
        print(banner("Retry semantics: LLM_MAX_RETRIES=3 means 3 TOTAL attempts, so at most 2 retries"))
        print()
        print(render(["Scripted outcomes", "Attempts", "Retries", "Final", "Propagated at once", "Delays s"], rows, "lrrllr"))
        print()
        print("delay = min(2 x 2^(attempt-1), 60) + uniform(0, 1); a rate-limit Retry-After value replaces the backoff term")
        print("deterministic backoff by failed attempt: " + ", ".join(f"{a}: {R.backoff_s(a):.0f} s" for a in range(1, 7)))
        print(f"worst case for one call that times out every time: 3 x {R.TIMEOUTS['read']:.0f} s read timeout + "
              f"{sum(R.backoff_s(a) for a in (1, 2)):.0f} s backoff (+ up to 2 s jitter) = {R.worst_case_call_s():.0f} s")
        print(f"harness request timeout is {R.HARNESS_REQUEST_TIMEOUT_S:.0f} s: a call that takes 200 s works in the service and fails in the harness")
        return EXIT_OK
    if name == "stale_cache":
        d = F.stale_cache(args.docs)
        rows = [[w, v["verdict"], v["events_total"], ", ".join(f"{k}={n}" for k, n in v["primary_model_events"].items()) or "-"]
                for w, v in d["verdicts"].items()]
        print(banner("Stale cache: which model served? (expected M5; verdicts of the model check)"))
        print()
        print(render(["Log window", "Verdict", "Events", "Models seen"], rows, "llrl"))
        print()
        print("validator LOW rate per repeat (primary M3:low in every arm):")
        print("  baseline arm (validator M6):                 " + ", ".join(pct(x, 2) for x in d["baseline_low"]))
        print("  'candidate' arm that really served M6:       " + ", ".join(pct(x, 2) for x in d["stale_low"]))
        print("  candidate arm that really served M5:         " + ", ".join(pct(x, 2) for x in d["true_low"]))
        print("the first two arms differ only by noise: a difference between them is the repeat noise, not a model effect")
        print("rule: only MODEL_CONFIRMED lets an arm count; a deployed config version is a permit, the log is the licence plate")
        return EXIT_OK
    if name == "bbox_skip":
        d = F.bbox_skip()
        rows = [[k, v["family"], v["bbox_calls"], v["total_calls"], "; ".join(v["notes"]) or "-"] for k, v in d.items()]
        print(banner("Bbox model M5: adding the prefix fixes effort for M5 and silently removes review images"))
        print()
        print(render(["Prefix table", "Bbox family", "Bbox calls", "Calls/doc", "Note"], rows))
        return EXIT_OK
    print(f"error: unknown scenario {name!r}; choose one of {', '.join(FAILURE_SCENARIOS)}")
    return EXIT_USAGE


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="run_demo.py", description=__doc__.split("\n\n")[0],
                                epilog="Exit codes: 0 ok, 1 FAIL / blocked, 2 bad usage, 3 INCONCLUSIVE / UNAVAILABLE.")
    sub = p.add_subparsers(dest="command", required=True)

    def common(sp, docs=40, repeats=3):
        sp.add_argument("--docs", type=int, default=docs, help="invented documents (20 cells each)")
        sp.add_argument("--repeats", type=int, default=repeats)
        sp.add_argument("--stale", action="store_true", help="use the stale routing table (the newest prefix is missing)")

    sub.add_parser("catalogue").set_defaults(fn=cmd_catalogue)
    sp = sub.add_parser("route")
    sp.add_argument("--model", required=True, help="synthetic API id, for example rz-m5, rx.3-m3, gx-m1, sx-m6")
    sp.add_argument("--effort")
    sp.add_argument("--temperature", type=float, default=0.0)
    sp.add_argument("--stale", action="store_true")
    sp.set_defaults(fn=cmd_route)
    sp = sub.add_parser("audit")
    sp.add_argument("--stale", action="store_true")
    sp.set_defaults(fn=cmd_audit)

    sp = sub.add_parser("calc")
    sp.add_argument("--form", default="form_x")
    sp.add_argument("--primary", default=DEFAULT_PRIMARY)
    sp.add_argument("--validator", default="M1")
    sp.add_argument("--secondary")
    sp.add_argument("--secondary-validator")
    sp.add_argument("--bbox")
    sp.add_argument("--rpm", type=float, default=R.DEFAULT_RATE_LIMIT_RPM)
    sp.add_argument("--docs", type=int, default=600, help="Monte-Carlo documents")
    sp.add_argument("--stale", action="store_true")
    sp.set_defaults(fn=cmd_calc)

    sp = sub.add_parser("screen")
    common(sp)
    sp.add_argument("--specs", nargs="*")
    sp.add_argument("--effort", help="screen one model at low, medium, high and with no effort sent")
    sp.add_argument("--repeats-for", nargs="*", help="fewer repeats for expensive models, for example M4=2")
    sp.set_defaults(fn=cmd_screen)

    sp = sub.add_parser("pair")
    sp.add_argument("--primary", default=DEFAULT_PRIMARY)
    sp.add_argument("--validators", nargs="+", default=["M1", "M2:low", "M3:low", "M5:low", "M6"])
    sp.add_argument("--docs", type=int, default=40)
    sp.add_argument("--check", action="store_true", help="compare the prediction with full arms")
    sp.set_defaults(fn=cmd_pair)

    for name, fn in (("select", cmd_select), ("decision", cmd_decision)):
        sp = sub.add_parser(name)
        sp.add_argument("--form", default="form_w")
        sp.add_argument("--primary", default=DEFAULT_PRIMARY)
        sp.add_argument("--baseline", default=DEFAULT_BASELINE, help="baseline VALIDATOR spec")
        sp.add_argument("--candidates", nargs="+", default=DEFAULT_CANDIDATES)
        sp.add_argument("--docs", type=int, default=40)
        sp.add_argument("--repeats", type=int, default=3)
        sp.set_defaults(fn=fn)

    sp = sub.add_parser("ab")
    sp.add_argument("--form", default="form_w")
    sp.add_argument("--primary", default=DEFAULT_PRIMARY)
    sp.add_argument("--baseline", default=DEFAULT_BASELINE, help="baseline VALIDATOR spec")
    sp.add_argument("--candidate", help="candidate VALIDATOR spec (default: the baseline, an A/A check)")
    sp.add_argument("--target", default="low_rate")
    sp.add_argument("--noise", action="store_true", help="run the baseline arm several times and show the spread")
    sp.add_argument("--docs", type=int, default=40)
    sp.add_argument("--repeats", type=int, default=3)
    sp.set_defaults(fn=cmd_ab)

    sp = sub.add_parser("contract")
    sp.add_argument("--scenario")
    sp.set_defaults(fn=cmd_contract)

    sp = sub.add_parser("p95")
    sp.add_argument("--ranks", action="store_true")
    sp.add_argument("--sweep", action="store_true")
    sp.add_argument("--limits", action="store_true")
    sp.add_argument("--calls", type=int, default=13)
    sp.add_argument("--call-mean", type=float, default=6.0)
    sp.add_argument("--call-sd", type=float, default=2.0)
    sp.add_argument("--rpm", type=float, default=R.DEFAULT_RATE_LIMIT_RPM)
    sp.add_argument("--slots", type=int, default=R.DEFAULT_MAX_CONCURRENT)
    sp.set_defaults(fn=cmd_p95)

    sp = sub.add_parser("failures")
    sp.add_argument("scenario", choices=FAILURE_SCENARIOS)
    sp.add_argument("--docs", type=int, default=40)
    sp.add_argument("--repeats", type=int, default=3)
    sp.set_defaults(fn=cmd_failures)
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if isinstance(exc.code, int) else EXIT_USAGE
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
