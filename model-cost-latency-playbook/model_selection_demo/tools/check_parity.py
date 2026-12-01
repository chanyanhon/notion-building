"""Optional: compare this demo's rules with a real workspace checkout (read-only).

How it is read-only: nothing is written (bytecode writing is switched off), no network, no environment variable is read.
Constants of the service client are read with ``ast`` (the service module is NOT imported: it needs the LLM client SDK and
settings). Three small modules of the workspace that use only the standard library ARE loaded by file path and run on the
demo's own synthetic inputs: ``comparability.py``, ``paired_analysis.py`` (workbench), ``tracking/metrics.py`` (nearest
rank) and ``ekyc_checks.py`` (model verdicts). The one function ``_model_family`` is extracted from the service source and
run on probe names built from the REAL prefix list, so the demo's family rule is checked against the real behaviour
without the demo containing a real model name.

Checks:
  1. service client constants: effort values, budgets per effort and the fallback budget, retry constants (3 total attempts,
     2 s base, 60 s cap, 1 s jitter), retryable error classes, timeouts, token-bucket formula, settings defaults;
  2. family rule: demo ``model_family`` (fed the real prefixes) equals the real ``_model_family`` on every probe;
  3. comparability: six compared items, verdicts on every demo scenario, UNAVAILABLE ahead of NOT_COMPARABLE;
  4. recorded execution contract: the four keys and their argparse defaults in the matrix runner;
  5. paired analysis: demo ``analyze_rows`` equals the real ``analyze_paired_rows`` on a demo arm;
  6. nearest rank: demo ``nearest_rank`` equals the repository helper for n = 1..40 and several percentiles;
  7. eKYC model verdicts: MODEL_CONFIRMED / MIXED / OTHER_MODEL / NO_EVENTS on the demo windows.

Exit codes: 0 parity, 1 a difference, 2 no checkout found (the demo is self-contained; this check is optional).
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import json
import sys
import textwrap
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import contract as C  # noqa: E402
import pairing as P  # noqa: E402
import routing as R  # noqa: E402
from common import DEMO_ROOT, EXIT_FAIL, EXIT_OK, EXIT_USAGE, SIM_NOTICE, nearest_rank  # noqa: E402

SERVICE_REL = Path("OCR_AWS") / "vision-document-ocr-service"
LLM_REL = SERVICE_REL / "app" / "pipeline" / "llm_service.py"
CONFIG_REL = SERVICE_REL / "app" / "core" / "config.py"
COMPARABILITY_REL = Path("ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py")
PAIRED_REL = Path("ocr_eval_workbench/src/ocr_eval_workbench/paired_analysis.py")
METRICS_REL = Path("ocr_eval_mlflow/src/ocr_eval_mlflow/tracking/metrics.py")
MATRIX_REL = Path("ocr_eval_mlflow/src/ocr_eval_mlflow/experiments/matrix.py")
EKYC_REL = Path("ocr_eval_projects/src/ocr_eval_projects/ekyc_checks.py")


def literal_assign(tree: ast.AST, target: str) -> Any:
    """The literal value assigned (or annotated-assigned) to a name anywhere in the tree, or None."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == target for t in node.targets):
            try:
                return ast.literal_eval(node.value)
            except ValueError:
                return None
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == target and node.value is not None:
            try:
                return ast.literal_eval(node.value)
            except ValueError:
                return None
    return None


def env_default(tree: ast.AST, name: str) -> str | None:
    """The default string of ``os.environ.get("NAME", "default")``."""
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "get"
                and len(node.args) >= 2 and isinstance(node.args[0], ast.Constant) and node.args[0].value == name
                and isinstance(node.args[1], ast.Constant)):
            return str(node.args[1].value)
    return None


def load_module(path: Path, name: str):
    """Load a standard-library-only module of the workspace by path (registered under a private name, then removed)."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    finally:
        sys.modules.pop(name, None)
    return module


def find_function(tree: ast.AST, name: str) -> ast.FunctionDef | None:
    return next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name), None)


def check_service(workspace: Path, problems: list[str], info: list[str]) -> None:
    llm = workspace / LLM_REL
    source = llm.read_text(encoding="utf-8")
    tree = ast.parse(source)
    pairs = [("_VALID_REASONING_EFFORTS", tuple(R.VALID_EFFORTS)), ("_REASONING_MAX_COMPLETION_TOKENS", dict(R.BUDGETS)),
             ("_REASONING_MAX_COMPLETION_TOKENS_DEFAULT", R.DEFAULT_BUDGET), ("_DEFAULT_MAX_RETRIES", R.DEFAULT_MAX_ATTEMPTS),
             ("_DEFAULT_BASE_DELAY", R.BASE_DELAY_S), ("_DEFAULT_MAX_DELAY", R.MAX_DELAY_S), ("_DEFAULT_JITTER", R.JITTER_S)]
    for name, expected in pairs:
        value = literal_assign(tree, name)
        if value is None:
            problems.append(f"service constant {name} not found as a literal")
        elif (tuple(value) if isinstance(expected, tuple) else value) != expected:
            problems.append(f"service {name} = {value!r}, demo has {expected!r}")
    for env, key in (("LLM_CONNECT_TIMEOUT", "connect"), ("LLM_READ_TIMEOUT", "read"), ("LLM_WRITE_TIMEOUT", "write")):
        default = env_default(tree, env)
        if default is None or float(default) != R.TIMEOUTS[key]:
            problems.append(f"service {env} default {default!r}, demo has {R.TIMEOUTS[key]!r}")
    if "pool=5.0" not in source.replace(" ", ""):
        problems.append("service pool timeout is no longer 5.0")
    retryable = next((n.value for n in ast.walk(tree) if isinstance(n, ast.Assign)
                      and any(isinstance(t, ast.Name) and t.id == "_RETRYABLE_EXCEPTIONS" for t in n.targets)), None)
    names = sorted(e.attr for e in retryable.elts) if isinstance(retryable, ast.Tuple) else []
    if len(names) != len(R.RETRYABLE):
        problems.append(f"service retries {len(names)} exception classes, demo lists {len(R.RETRYABLE)} kinds")
    else:
        info.append(f"retryable classes in the service: {', '.join(names)} ({len(names)}), demo kinds: {', '.join(R.RETRYABLE)}")
    if "float(settings.llm_rate_limit_rpm) / 60.0" not in source or "capacity=float(settings.llm_rate_limit_rpm)" not in source:
        problems.append("token bucket is no longer capacity = rpm, refill = rpm / 60")
    config = ast.parse((workspace / CONFIG_REL).read_text(encoding="utf-8"))
    for name, expected in (("llm_max_concurrent", R.DEFAULT_MAX_CONCURRENT), ("llm_rate_limit_rpm", R.DEFAULT_RATE_LIMIT_RPM),
                           ("max_concurrent_segments", R.DEFAULT_SEGMENT_BATCH), ("DEFAULT_REASONING_EFFORT", R.DEFAULT_EFFORT)):
        value = literal_assign(config, name)
        if value != expected:
            problems.append(f"service setting {name} = {value!r}, demo has {expected!r}")
    # family rule: run the REAL function on probes built from the REAL prefixes
    prefixes = literal_assign(tree, "_REASONING_PREFIXES")
    fn = find_function(tree, "_model_family")
    if prefixes is None or fn is None:
        problems.append("service _model_family or _REASONING_PREFIXES not found")
        return
    fn.decorator_list = []
    code = ast.unparse(ast.Module(body=[fn], type_ignores=[]))
    namespace: dict[str, Any] = {}
    exec(compile(textwrap.dedent(code), "<service _model_family>", "exec"), namespace)  # a pure string function
    stub = type("Stub", (), {"_REASONING_PREFIXES": tuple(prefixes)})
    startswith_consts = [n.args[0].value for n in ast.walk(fn) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                         and n.func.attr == "startswith" and n.args and isinstance(n.args[0], ast.Constant)]
    returns = [n.value.value for n in sorted((n for n in ast.walk(fn) if isinstance(n, ast.Return) and isinstance(n.value, ast.Constant)),
                                             key=lambda n: n.lineno)]
    if not startswith_consts or len(returns) != 3:
        problems.append("service _model_family no longer has the expected shape (JSON prefix, reasoning prefixes, default)")
        return
    json_prefix = startswith_consts[0]
    label = {returns[0]: R.FAMILY_JSON, returns[1]: R.FAMILY_REASONING, returns[2]: R.FAMILY_DEFAULT}
    probes = ["", "unknown-model", "x" + json_prefix] + [f"{json_prefix}-probe", f"vendor/{json_prefix}-probe"]
    for p in prefixes:
        probes += [f"{p}probe", f"vendor/{p.upper()}probe", f"Some/Deep/{p}probe"]
    bad = 0
    for probe in probes:
        real = label[namespace["_model_family"](stub, probe)]
        demo = R.model_family(probe, tuple(prefixes), json_prefix)
        if real != demo:
            bad += 1
            problems.append(f"family rule differs on a probe: real {real}, demo {demo}")
    info.append(f"family rule: {len(probes)} probes from {len(prefixes)} real prefixes, {bad} differences "
                f"(the demo uses {len(R.REASONING_PREFIXES)} synthetic prefixes; the real list has {len(prefixes)})")


def check_comparability(workspace: Path, problems: list[str], info: list[str]) -> None:
    path = workspace / COMPARABILITY_REL
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names = next((tuple(e.value for e in n.iter.elts) for n in ast.walk(tree) if isinstance(n, ast.For)
                  and isinstance(n.iter, ast.Tuple) and n.iter.elts and all(isinstance(e, ast.Constant) for e in n.iter.elts)), ())
    if names != C.COMPARED_ITEMS:
        problems.append(f"compared items differ: real {names}, demo {C.COMPARED_ITEMS}")
    real = load_module(path, "_parity_comparability")
    count = 0
    for name, sc in C.scenarios().items():
        mine = C.compare_pair_context(sc["left"], sc["right"])
        theirs = real.compare_pair_context(sc["left"], sc["right"])
        count += 1
        if mine["status"] != theirs.status or mine["checks"] != dict(theirs.checks):
            problems.append(f"comparability differs on scenario {name}: real {theirs.status} {dict(theirs.checks)}, demo {mine['status']} {mine['checks']}")
    info.append(f"comparability: {count} scenarios compared against the real function")


def check_contract(workspace: Path, problems: list[str], info: list[str]) -> None:
    tree = ast.parse((workspace / MATRIX_REL).read_text(encoding="utf-8"))
    contract_dicts = [n for n in ast.walk(tree) if isinstance(n, ast.Dict)
                      and {k.value for k in n.keys if isinstance(k, ast.Constant)} == set(C.RECORDED_KEYS)]
    if not contract_dicts:
        problems.append("no dict with exactly the four recorded execution-contract keys in the matrix runner")
    defaults: dict[str, Any] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "add_argument" and node.args \
                and isinstance(node.args[0], ast.Constant):
            for kw in node.keywords:
                if kw.arg == "default" and isinstance(kw.value, ast.Constant):
                    defaults[node.args[0].value] = kw.value.value
    expected = {"--document-concurrency": C.DEFAULT_CONTRACT["document_concurrency"],
                "--request-timeout-s": C.DEFAULT_CONTRACT["request_timeout_s"], "--max-retries": C.DEFAULT_CONTRACT["max_retries"],
                "--parallel": C.DEFAULT_CONTRACT["parallel"]}
    for flag, value in expected.items():
        if defaults.get(flag) != value:
            problems.append(f"matrix runner default {flag} = {defaults.get(flag)!r}, demo has {value!r}")
    info.append(f"execution contract: {len(contract_dicts)} dict(s) with the four keys; harness timeout/retries "
                f"{R.HARNESS_REQUEST_TIMEOUT_S}/{R.HARNESS_MAX_RETRIES} vs service read timeout {R.TIMEOUTS['read']}")


def check_paired(workspace: Path, problems: list[str], info: list[str]) -> None:
    from arms import ArmConfig, make_profile, run_arm
    real = load_module(workspace / PAIRED_REL, "_parity_paired")
    run = run_arm(ArmConfig("parity", make_profile("form_w", "M3:low", "M6"), 20), 101)
    rows = [{"document_id": str(r["doc"]), "field_name": r["field"], "primary_gt_canonical_match": r["primary_ok"],
             "validator_gt_canonical_match": r["validator_ok"], "primary_validator_canonical_match": r["high"]} for r in run.rows]
    mine = P.analyze_rows(rows)
    theirs = real.analyze_paired_rows(rows, form_name="demo", pipeline_a="a", pipeline_b="b").to_dict()
    for key, value in mine["overall"].items():
        other = theirs["overall"].get(key)
        if other is None or (isinstance(value, float) and abs(value - other) > 1e-12) or (not isinstance(value, float) and value != other):
            problems.append(f"paired analysis overall.{key} differs: real {other!r}, demo {value!r}")
    for key in ("high_coverage", "high_precision", "escaped_high_wrong", "escaped_high_wrong_high_rows", "low_error_recall"):
        a, b = mine["confidence"][key], theirs["confidence"][key]
        if (a is None) != (b is None) or (a is not None and abs(a - b) > 1e-12):
            problems.append(f"paired analysis confidence.{key} differs: real {b!r}, demo {a!r}")
    duplicate = rows[:1] + rows[:1]
    for fn, name in ((P.analyze_rows, "demo"), (lambda r: real.analyze_paired_rows(r, form_name="d", pipeline_a="a", pipeline_b="b"), "real")):
        try:
            fn(duplicate)
            problems.append(f"{name} paired analysis accepted a duplicate row")
        except ValueError:
            pass
    info.append(f"paired analysis: {len(rows)} cells compared (counts, rescue, Jaccard, phi, confidence block, duplicate refusal)")


def check_nearest_rank(workspace: Path, problems: list[str], info: list[str]) -> None:
    real = load_module(workspace / METRICS_REL, "_parity_metrics")
    count = 0
    for n in range(1, 41):
        values = [(i * 7919) % 101 / 3 for i in range(n)]
        for p in (50, 90, 95, 99):
            count += 1
            if nearest_rank(values, p) != real.nearest_rank(values, p):
                problems.append(f"nearest_rank differs for n={n}, p={p}")
    info.append(f"nearest rank: {count} cases compared")


def check_model_verdicts(workspace: Path, problems: list[str], info: list[str]) -> None:
    import failures as F
    real = load_module(workspace / EKYC_REL, "_parity_ekyc")
    if tuple(real.VERDICTS) != ("MODEL_CONFIRMED", "MIXED", "OTHER_MODEL", "NO_EVENTS"):
        problems.append(f"real verdict list changed: {real.VERDICTS}")
    windows = {"none": [], "old": F.container_events(6, 0), "mixed": F.container_events(4, 2), "new": F.container_events(0, 6)}
    for name, events in windows.items():
        wire = [{"message": json.dumps({"primary_model": e["model"]}), "timestamp": 0, "logStreamName": e["container"]} for e in events]
        theirs = real.summarize_model_events(wire, "M5")["verdict"]
        mine = F.summarize_model_events(events, "M5")["verdict"]
        if theirs != mine:
            problems.append(f"model verdict differs on window {name}: real {theirs}, demo {mine}")
    info.append("model verdicts: 4 windows compared against the real function")


def check(workspace: Path) -> tuple[list[str], list[str]]:
    problems: list[str] = []
    info: list[str] = []
    for fn in (check_service, check_comparability, check_contract, check_paired, check_nearest_rank, check_model_verdicts):
        try:
            fn(workspace, problems, info)
        except FileNotFoundError as exc:
            info.append(f"{fn.__name__}: skipped, file not found ({Path(str(exc.filename)).name})")
    return problems, info


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Exit codes: 0 parity, 1 difference, 2 no checkout.")
    parser.add_argument("--workspace", default=str(DEMO_ROOT.parents[2]), help="workspace root that holds OCR_AWS, ocr_eval_mlflow, ocr_eval_workbench, ocr_eval_projects")
    args = parser.parse_args(argv)
    workspace = Path(args.workspace)
    if not (workspace / LLM_REL).is_file():
        print(f"no service checkout under {workspace}: this check is optional; the demo is self-contained")
        return EXIT_USAGE
    problems, info = check(workspace)
    print(f"PARITY with the checkout\n{SIM_NOTICE}")
    for line in info:
        print(f"info: {line}")
    for line in problems:
        print(f"DIFF: {line}")
    print("PASS" if not problems else f"FAIL: {len(problems)} difference(s)")
    return EXIT_OK if not problems else EXIT_FAIL


if __name__ == "__main__":
    raise SystemExit(main())
