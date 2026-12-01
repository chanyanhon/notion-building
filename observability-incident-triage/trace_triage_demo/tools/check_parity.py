"""Optional: compare this demo's schema and lists with a real workspace checkout (read-only; nothing is imported or run).

Checks, by parsing the source with ``ast``:
  1. every event the demo generates exists in the service, with the same component and stage when those are constants,
     and every dimension of the demo's table appears as a keyword at some emit site of that event;
  2. the reasoning-model prefixes and the per-effort completion budgets match the service;
  3. TRACE_MARKERS matches ocr_eval_projects bugfix.py; ROOT_CAUSES and TRACKS match cases.py and case_workflow.py.
It also lists events the service emits that the demo does not generate (information, not a failure).

Exit codes: 0 parity, 1 a difference, 2 no checkout found (the demo is self-contained; this check is optional).
"""

from __future__ import annotations

import argparse
import ast
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import schema as S  # noqa: E402
from common import DEMO_ROOT, EXIT_FAIL, EXIT_OK, EXIT_USAGE, SIM_NOTICE  # noqa: E402

SERVICE_REL = Path("OCR_AWS") / "vision-document-ocr-service"
EMITTERS = ("emit_latency_event", "LatencyTimer")


def scan_events(service_root: Path) -> dict[str, dict[str, set[Any]]]:
    sites: dict[str, dict[str, set[Any]]] = {}
    for path in sorted((service_root / "app").rglob("*.py")):
        if path.name == "latency_logging.py":
            continue
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            func = node.func
            name = func.id if isinstance(func, ast.Name) else func.attr if isinstance(func, ast.Attribute) else None
            if name not in EMITTERS or not node.args:
                continue
            first = node.args[0]
            if not (isinstance(first, ast.Constant) and isinstance(first.value, str)):
                continue
            entry = sites.setdefault(first.value, {"kw": set(), "component": set(), "stage": set()})
            for kw in node.keywords:
                if kw.arg:
                    entry["kw"].add(kw.arg)
                    if kw.arg in ("component", "stage") and isinstance(kw.value, ast.Constant):
                        entry[kw.arg].add(kw.value.value)
    return sites


def literal_assign(path: Path, target: str) -> Any:
    """The literal value assigned to a module-level or class-level name, or None."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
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


def check(workspace: Path) -> tuple[list[str], list[str]]:
    service = workspace / SERVICE_REL
    problems: list[str] = []
    info: list[str] = []
    sites = scan_events(service)
    for name, (component, stage, dims) in S.EVENTS.items():
        entry = sites.get(name)
        if entry is None:
            problems.append(f"event {name}: not emitted anywhere in the service")
            continue
        if entry["component"] and component not in entry["component"]:
            problems.append(f"event {name}: component {component!r} not among {sorted(entry['component'])}")
        if entry["stage"] and stage not in entry["stage"]:
            problems.append(f"event {name}: stage {stage!r} not among {sorted(entry['stage'])}")
        missing = [d for d in dims if d not in entry["kw"]]
        if missing:
            problems.append(f"event {name}: dimensions never seen as a keyword: {missing}")
    extra = sorted(set(sites) - set(S.EVENTS))
    info.append(f"events emitted by the service that the demo does not generate ({len(extra)}): {', '.join(extra)}")
    llm = service / "app" / "pipeline" / "llm_service.py"
    prefixes = literal_assign(llm, "_REASONING_PREFIXES")
    if prefixes is not None and tuple(prefixes) != S.REASONING_PREFIXES:
        problems.append("reasoning prefixes differ from the service")
    budgets = literal_assign(llm, "_REASONING_MAX_COMPLETION_TOKENS")
    if budgets is not None and dict(budgets) != S.REASONING_MAX_COMPLETION_TOKENS:
        problems.append("reasoning completion budgets differ from the service")
    markers = literal_assign(workspace / "ocr_eval_projects" / "src" / "ocr_eval_projects" / "bugfix.py", "TRACE_MARKERS")
    if markers is not None and dict(markers) != S.TRACE_MARKERS:
        problems.append("TRACE_MARKERS differ from bugfix.py")
    causes = literal_assign(workspace / "ocr_eval_projects" / "src" / "ocr_eval_projects" / "cases.py", "ROOT_CAUSES")
    if causes is not None and tuple(causes) != S.ROOT_CAUSES:
        problems.append("ROOT_CAUSES differ from cases.py")
    tracks = literal_assign(workspace / "ocr_eval_projects" / "src" / "ocr_eval_projects" / "case_workflow.py", "TRACKS")
    if tracks is not None and tuple(tracks) != S.TRACKS:
        problems.append("TRACKS differ from case_workflow.py")
    return problems, info


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Exit codes: 0 parity, 1 difference, 2 no checkout.")
    parser.add_argument("--workspace", default=str(DEMO_ROOT.parents[2]), help="workspace root that holds OCR_AWS and ocr_eval_projects")
    args = parser.parse_args(argv)
    workspace = Path(args.workspace)
    if not (workspace / SERVICE_REL / "app").is_dir():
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
