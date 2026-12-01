"""Plain-text report builders for the model selection demo. Every report starts with the SIMULATION notice.

Each function returns a string; ``run_demo.py`` prints it. Nothing here reads a file or the clock.
"""

from __future__ import annotations

from typing import Any, Mapping, Sequence

import routing as R
from catalogue import CLASSES, FIELDS_PER_CLASS, FORMS, KIND_TOKENS, MODELS, call_cost
from common import banner, fmt_s, pct, ratio, render
from contract import (DEFAULT_CONTRACT, DOCUMENTED_ATTRIBUTES, RECORDED_KEYS, compare_pair_context,
                      latency_comparability, tag_run)
from p95 import rank_for


# ----------------------------------------------------------------------------- catalogue and routing

def catalogue_report() -> str:
    rows = []
    for label, m in MODELS.items():
        low = m.profile("low" if m.reasoning_capable else "none")
        rows.append([label, m.api_id, f"{100 * m.overall_accuracy():.1f}%", f"{m.consistency:.2f}",
                     f"{low.lat_mean:.0f}/{low.lat_sd:.0f}", f"{m.price_in}/{m.price_out}", f"{100 * m.transient_rate:.1f}%",
                     "low/medium/high" if m.reasoning_capable else "none"])
    head = ["Model", "API id", "Acc*", "Consist.", "Lat s mean/sd*", "Price in/out", "Transient", "Efforts"]
    table = render(head, rows, "llrrrrrl")
    stories = [f"  {label}: {m.story}" for label, m in MODELS.items()]
    classes = render(["Class", "Fields", *MODELS], [[c, FIELDS_PER_CLASS[c], *[f"{100 * m.accuracy[c]:.1f}%" for m in MODELS.values()]]
                                                       for c in CLASSES], "lr" + "r" * len(MODELS))
    tok = ", ".join(f"{k} {i}/{o}" for k, (i, o) in KIND_TOKENS.items())
    return "\n".join([
        banner("Model catalogue (invented M1..M6)"), "", table, "", *stories, "",
        "* accuracy is the weighted mean over the 20-field layout at the reference profile (effort low for the reasoning models);",
        "  latency is for a whole-page call at that profile; prices are ILLUSTRATIVE per 1M tokens (input/output).", "",
        "Accuracy per field class (reference profile):", classes, "",
        f"Tokens per call kind (ILLUSTRATIVE, input/output; reasoning tokens are added to the output): {tok}",
    ])


def routing_report(model: str, effort: str | None, prefixes: Sequence[str], temperature: float = 0.0) -> str:
    req = R.build_request(model, effort, "low", temperature, prefixes=prefixes)
    sent = ", ".join(f"{k}={v}" for k, v in req.sent.items())
    return "\n".join([
        banner(f"Routing of {model!r}"), "",
        f"family:        {req.family}   (rule: lower-case, keep the part after the last '/', first matching prefix)",
        f"call style:    {req.style}",
        f"sent:          {sent}",
        f"NOT sent:      {', '.join(req.omitted)}",
        f"effort sent:   {req.effort_in_effect or 'none'}",
        f"budget:        {R.budget_for(req.effort_in_effect) if req.effort_in_effect else 'n/a (no completion budget for this family)'}",
        f"reasoning prefixes in this table: {', '.join(prefixes)}",
    ])


def audit_report(prefixes: Sequence[str], title: str) -> str:
    from failures import routing_audit
    rows = routing_audit(prefixes)
    bad = [r for r in rows if r[3] != "ok"]
    return "\n".join([banner(title), "", render(["Model", "API id", "Family", "Check"], rows),
                      "", f"{len(bad)} model(s) route to the wrong family" if bad else "every reasoning-capable model routes to the reasoning family"])


# ----------------------------------------------------------------------------- calc

def calc_report(exp, profile, prefixes_name: str, rpm: float) -> str:
    form = FORMS[profile.form]
    rows = []
    for r in exp.roles:
        rows.append([r.role, f"{r.model}" + (f":{r.sent_effort}" if r.sent_effort else ""), r.family, r.kind, r.n_calls,
                     f"{r.cost_per_call:.5f}", f"{r.cost:.5f}", f"{r.lat_mean:.1f}"])
    counts = {r.role: r.n_calls for r in exp.roles}
    formula = " + ".join(f"{k} {counts.get(k, 0)}" for k in ("primary", "secondary", "validator", "secondary_validator", "bbox"))
    notes = [f"note: {r.role}: {n}" for r in exp.roles for n in r.notes]
    lines = [
        banner(f"Calls, cost and latency of a profile (form {form.name}: {form.note}; routing table: {prefixes_name})"), "",
        render(["Role", "Model:effort sent", "Family", "Kind", "Calls", "Cost/call", "Cost/doc", "Lat s/call"], rows, "lllllrrr"), "",
        f"calls per document = {formula} = {exp.calls}",
        f"expected attempts per document (retries included) = {exp.attempts_expected:.2f}  [1 + p + p^2 per call, 3 attempts]",
        f"cost per document (ILLUSTRATIVE) = {exp.cost_per_doc:.5f}   per 1000 documents = {1000 * exp.cost_per_doc:.2f}",
        f"latency, lanes and validators OVERLAPPED:   mean {exp.latency_mean:.1f} s   p95 {exp.latency_p95:.1f} s",
        f"latency if everything ran SERIALLY:         mean {exp.serial_mean:.1f} s   p95 {exp.serial_p95:.1f} s",
        f"limiter ceiling of ONE process at {rpm:.0f} requests/min: {exp.docs_per_minute_ceiling:.2f} documents/min "
        "(each attempt takes one token; the deployed value is not known)",
    ]
    return "\n".join(lines + notes)


# ----------------------------------------------------------------------------- screening and pairing

def screen_report(rows, title: str, note: str = "") -> str:
    table = []
    for r in rows:
        eff = r.effort_sent or ("none" if r.pkey == "none" else "NOT SENT")
        table.append([r.spec if r.pkey != "default" or ":" not in r.spec else r.spec, eff, r.repeats,
                      pct(r.accuracy, 1), pct(r.majority_accuracy, 1), f"{r.inconsistent}/{r.cells}",
                      pct(r.class_accuracy["handwritten"], 1), pct(r.class_accuracy["blank_box"], 1),
                      f"{r.retries}/{r.calls}", fmt_s(r.lat_mean_s), fmt_s(r.lat_p95_s), f"{r.cost_per_1k_docs:.2f}"])
    head = ["Spec", "Effort sent", "Rep.", "Accuracy", "Majority", "Inconsistent", "Handwr.", "Blank box", "Retries/calls",
            "Lat mean s", "Lat p95 s", "Cost/1k docs"]
    out = [banner(title), "", render(head, table, "llrrrrrrrrrr"), "",
           "Accuracy is pooled over repeats (correct cells / cells x repeats); Majority is the per-cell majority of the repeats;",
           "Inconsistent = cells whose reading changed between repeats (stability); cost per 1k documents is ILLUSTRATIVE (one whole-page call per document)."]
    if note:
        out += ["", note]
    notes = sorted({n for r in rows for n in r.notes})
    return "\n".join(out + [f"note: {n}" for n in notes])


def pairing_report(validators: Sequence[str], analyses: Mapping[str, Mapping[str, Any]], primary: str, n_docs: int,
                   checks: Mapping[str, Mapping[str, Any]] | None = None) -> str:
    rows = []
    for spec in validators:
        a = analyses[spec]
        rows.append([spec, pct(a["low_rate"], 1), pct(a["high_coverage"], 1), pct(a["high_precision"], 1),
                     f"{a['escaped_high_wrong_count']} ({pct(a['escaped_high_wrong'], 2)})", a["primary_only_correct"],
                     a["validator_only_correct"], a["both_wrong"], pct(a["rescue_rate"], 0), f"{a['jaccard']:.2f}",
                     f"{a['phi']:.2f}"])
    head = ["Validator", "LOW rate", "HIGH cov.", "HIGH prec.", "Escaped HIGH-wrong", "Primary only", "Validator only",
            "Both wrong", "Rescue", "Jaccard", "phi"]
    out = [banner(f"Offline pairing: saved primary outputs ({primary}) x saved validator-only outputs, {n_docs} documents, 3 repeats"),
           "", render(head, rows, "lrrrrrrrrrr"), "",
           "Cells: Primary only = false alarms (primary right, validator wrong -> LOW); Validator only = rescues (primary wrong, validator right);",
           "Both wrong = shared errors (HIGH-wrong when the wrong values agree). Rescue = Validator only / primary errors.",
           "Jaccard = both wrong / (all wrong in either); phi = correlation of the two correctness flags."]
    if checks:
        rows2 = []
        for spec in validators:
            c = checks[spec]
            lo, hi = min(c["low_rates"]), max(c["low_rates"])
            pred = analyses[spec]["low_rate"]
            inside = lo - c["tolerance"] <= pred <= hi + c["tolerance"]
            rows2.append([spec, pct(pred, 2), f"{pct(lo, 2)} .. {pct(hi, 2)}", pct(c["pooled"], 2),
                          f"{100 * (pred - c['pooled']):+.2f} pts", "within the full-arm band" if inside else "OUTSIDE the band"])
        out += ["", "Prediction against full arms (fresh noise seeds 101..103, whole pipeline):",
                render(["Validator", "Predicted LOW", "Full-arm LOW band", "Full-arm pooled", "Difference", "Verdict"], rows2, "lrrrrl"),
                "Tolerance: the band widened by 0.5 point. A prediction inside the band is as good as the repeats allow; it is not approval."]
    return "\n".join(out)


# ----------------------------------------------------------------------------- select

def select_report(ev) -> str:
    cards = []
    for spec, r in ev.candidates.items():
        c, p = r["card"], r["pooled"]
        cards.append([spec, pct(c["validator_accuracy"], 1), f"{c['inconsistent_per_1000']:.0f}", f"{c['latency_p95_s']:.1f}",
                      f"{c['cost_per_doc']:.4f}", pct(p["low_rate"], 1), pct(p["escaped_high_wrong"], 2), r["verdict"],
                      "front" if not ev.dominated_by[spec] else "dominated by " + ", ".join(ev.dominated_by[spec])])
    base = ev.base_pooled
    base_label = f"{ev.baseline} (baseline)"
    cards.insert(0, [base_label, pct(base["validator_accuracy"], 1), f"{ev.base_card['inconsistent_per_1000']:.0f}", f"{base['latency_p95_s']:.1f}", f"{base['cost_per_doc']:.4f}",
                     pct(base["low_rate"], 1), pct(base["escaped_high_wrong"], 2), "-",
                     "front" if not ev.dominated_by[base_label] else "dominated by " + ", ".join(ev.dominated_by[base_label])])
    head = ["Candidate (validator)", "Valid. acc.", "Unstable/1000", "p95 s", "Cost/doc", "LOW rate", "Esc. HIGH-wrong", "Gates", "Pareto"]
    names = [r.name for r in next(iter(ev.candidates.values()))["gates"]]
    matrix = []
    mark = {"PASS": "pass", "FAIL": "FAIL", "WITHIN_NOISE": "noise"}
    for i, name in enumerate(names):
        matrix.append([name, *[mark[r["gates"][i].status] for r in ev.candidates.values()]])
    out = [banner(f"Four-axis scorecard and gates: form {ev.form}, primary {ev.primary}, baseline validator {ev.baseline}, "
                  f"{ev.repeats} repeat(s) per side"), "",
           render(head, cards, "lrrrrrrll"), "",
           "Axes: accuracy (validator accuracy), stability (cells that change between repeats per 1000), latency (document p95),",
           "cost (ILLUSTRATIVE). Pareto: 'front' = no other candidate is at least as good on all four axes and better on one.", "",
           "Gates against the WORST baseline run (pass / FAIL / noise = violation inside the baseline spread):",
           render(["Gate", *ev.candidates], matrix, "l" + "r" * len(ev.candidates)), ""]
    failing = []
    for spec, r in ev.candidates.items():
        for g in r["gates"]:
            if g.status != "PASS":
                failing.append(f"  {spec}: {g.name} {g.status}: value {g.value}, limit {g.limit} [{g.origin}] ({g.detail})")
    out += ["Gates that did not pass:"] + (failing or ["  none"])
    passing = [s for s, r in ev.candidates.items() if r["verdict"] == "PASS"]
    front = [s for s in passing if not ev.dominated_by[s]]
    out += ["", "Passing all gates: " + (", ".join(passing) or "none"),
            "Passing and on the Pareto front: " + (", ".join(front) or "none")]
    if ev.first_pass:
        out.append(f"FIRST PASS ({ev.repeats} repeat per side): the spread is unknown, so treat every status as a screen, not a verdict.")
    out.append("A gate pass is not approval: real jobs, per-document checks and UAT repeats are outside this demo.")
    return "\n".join(out)


def decision_record(ev, chosen: str | None) -> str:
    lines = [banner("Decision record (template filled from the simulation; every number is SIMULATION)"), ""]
    if chosen is None:
        lines += ["Change:        none recommended: no candidate passes all gates", "Evidence class: SIMULATION only"]
        return "\n".join(lines + ["Next:          pick another lever, or ask the owner to accept a named trade-off in writing"])
    r, base = ev.candidates[chosen], ev.base_pooled
    p = r["pooled"]
    lines += [
        f"Change:        validator {ev.baseline} -> {chosen} on form {ev.form} (primary stays {ev.primary})",
        "Evidence:      full arms, " + f"{ev.repeats} repeats per side, seeded; scope: these invented documents only",
        f"Accuracy:      validator {pct(base['validator_accuracy'], 1)} -> {pct(p['validator_accuracy'], 1)}; primary accuracy unchanged by design",
        f"Routing:       LOW rate {pct(base['low_rate'], 1)} -> {pct(p['low_rate'], 1)}; HIGH precision {pct(base['high_precision'], 1)} -> {pct(p['high_precision'], 1)}; "
        f"escaped HIGH-wrong {pct(base['escaped_high_wrong'], 2)} -> {pct(p['escaped_high_wrong'], 2)}",
        f"Latency:       p95 {base['latency_p95_s']:.1f} s -> {p['latency_p95_s']:.1f} s (harness-style, document concurrency 1, no limiter)",
        f"Cost:          {base['cost_per_doc']:.4f} -> {p['cost_per_doc']:.4f} per document (ILLUSTRATIVE prices)",
        "Gates:         all passed (list in the select report); the cost gate is a DEMO CHOICE",
        "Not covered:   real documents, provider variance by time of day, production limiter settings, per-document flips",
        "Rollback:      revert the config copy and restore the pre-change backup of the deployed items (see the release package)",
        "Verify after:  the model named in the call events equals the intended model (identity from logs, not from the config version)",
        "Approval:      NOT given by this record",
    ]
    return "\n".join(lines)


# ----------------------------------------------------------------------------- A/B

def ab_report(result, base_label: str, cand_label: str) -> str:
    gate_rows = [[g.name, g.value, g.limit, g.status, g.origin] for g in result.gates]
    return "\n".join([
        banner(f"A/B: baseline {base_label} against candidate {cand_label}"), "",
        f"verdict: {result.verdict}   target: {result.target} ({result.target_status})   repeats per side: {result.repeats}", "",
        render(["Metric", "Baseline band (min .. max)", "Baseline spread", "Candidate band", "Candidate pooled"], result.band_rows, "lrrrr"), "",
        "Gates against the worst baseline run:", render(["Gate", "Candidate", "Limit", "Status", "Origin"], gate_rows, "lrrll"), "",
        *[f"- {x}" for x in result.reasons], *[f"- warning: {w}" for w in result.warnings]])


def noise_report(aa: Mapping[str, Any], form: str, primary: str, validator: str) -> str:
    sums = aa["summaries"]
    rows = [[f"repeat {i + 1}", pct(s["low_rate"], 2), pct(s["accuracy"], 2), pct(s["validator_accuracy"], 2),
             pct(s["escaped_high_wrong"], 2), f"{s['latency_p95_s']:.1f}"] for i, s in enumerate(sums)]
    for label, fn in (("min", min), ("max", max)):
        rows.append([label] + [pct(fn(s[m] for s in sums), 2) for m in ("low_rate", "accuracy", "validator_accuracy", "escaped_high_wrong")]
                    + [f"{fn(s['latency_p95_s'] for s in sums):.1f}"])
    pc, tc = aa["primary_flips"]
    vc, _ = aa["validator_flips"]
    return "\n".join([
        banner(f"A/A noise: the SAME arm {len(sums)} times (form {form}, primary {primary}, validator {validator})"), "",
        render(["", "LOW rate", "Primary acc.", "Validator acc.", "Esc. HIGH-wrong", "p95 s"], rows, "lrrrrr"), "",
        f"cells whose primary reading changed between repeats: {ratio(pc, tc)}",
        f"cells whose validator reading changed between repeats: {ratio(vc, tc)}",
        f"per-cell majority accuracy: primary {pct(aa['primary_majority'], 2)}, validator {pct(aa['validator_majority'], 2)}",
        "Nothing was changed between the repeats, yet every metric moved: that spread is the noise a real change must beat."])


# ----------------------------------------------------------------------------- contract

def contract_report(name: str, sc: Mapping[str, Any]) -> str:
    res = compare_pair_context(sc["left"], sc["right"])
    checks = [[k, v] for k, v in res["checks"].items()]
    tags_l = tag_run(sc["left_contract"], sc.get("extras"))
    tags_r = tag_run(sc["right_contract"], sc.get("right_extras", sc.get("extras")))
    tag_rows = [[a, sl, vl, vr] for (a, sl, vl), (_, _, vr) in zip(tags_l, tags_r)]
    return "\n".join([
        banner(f"Comparability: {name}: {sc['story']}"), "",
        render(["Documented attribute", "Left status", "Left value", "Right value"], tag_rows),
        "", render(["Compared item", "Result"], checks),
        "", f"verdict: {res['status']}   mismatches: {', '.join(res['mismatches']) or 'none'}",
        f"latency: {latency_comparability(sc['left_contract'], sc['right_contract'])}"])


def contract_header() -> str:
    rec = ", ".join(f"{k}={DEFAULT_CONTRACT[k]}" for k in RECORDED_KEYS)
    notrec = ", ".join(a for a, k in DOCUMENTED_ATTRIBUTES.items() if k is None)
    return "\n".join([banner("Execution contract and comparability verdicts"), "",
                      f"recorded by the matrix runner (4 keys, defaults): {rec}",
                      f"documented but NOT recorded (4): {notrec}",
                      "compared items (6): form, dataset_release, evaluation_hash, document_set_hash, field_policy_hash, execution_contract_hash",
                      "missing item -> UNAVAILABLE (wins) | differing item -> NOT_COMPARABLE | all equal -> PASS"])


# ----------------------------------------------------------------------------- p95

def _ordinal(k: int) -> str:
    if k == 1:
        return "the maximum"
    suffix = "th" if 10 <= k % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(k % 10, "th")
    return f"the {k}{suffix} largest"


def ranks_report() -> str:
    rows = [[n, rank_for(n, 95), f"{100 * rank_for(n, 95) / n:.0f}%", _ordinal(n - rank_for(n, 95) + 1)]
            for n in (5, 10, 19, 20, 21, 40, 100, 200)]
    return "\n".join([banner("Nearest-rank p95: which value is the 95th percentile"), "",
                      render(["Documents n", "Rank = ceil(0.95 n)", "Rank / n", "Value taken"], rows, "rrrl"), "",
                      "With 5 to 20 documents p95 is the maximum or the second largest value: one slow document sets it."])


def queue_report(title: str, results, attr: str, header: str) -> str:
    rows = [[getattr(r, attr), r.n_docs, r.calls_per_doc, f"{r.call_latency_mean_s:.1f}", f"{r.mean_s:.1f}", f"{r.p95_s:.1f}",
             f"{r.mean_limiter_wait_s:.2f}", f"{r.mean_semaphore_wait_s:.2f}", f"{r.docs_per_minute:.2f}"] for r in results]
    return "\n".join([banner(title), "",
                      render([header, "Docs", "Calls/doc", "Call mean s", "Doc mean s", "Doc p95 s", "Limiter wait s", "Semaphore wait s",
                              "Docs/min"], rows, "r" * 9)])
