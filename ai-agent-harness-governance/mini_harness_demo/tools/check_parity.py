#!/usr/bin/env python3
"""Optional parity check: does the toy validator agree with the REAL checklist validator on rule classes,
and does the toy hook ask where the real hook asks for the ordinary classes? (SIMULATION records)

Safe by construction:
* The real `case_workflow.py` is loaded directly from its file under a stub package whose dataset-pin and
  parity modules are inert; only the pure function `validate_workflow` is called, on records built in memory.
* The real hook file is loaded the same way and only `pre_tool_use` is called, in process, with ordinary
  command text of the classes push / hard reset / stash / skip-checks / recursive delete / ticket write and a
  harmless read. Nothing is executed, no subprocess is started (commit commands, which would look up a git
  branch, are not used), no file is written, no network.
* The real DENY rules and the dataset rules are NOT compared: that would need the real path and script
  names. The Stop hook is not called (it runs the checks).
* Dataset pins (rule R17) are not compared; the real pin check reads ledgers from disk.

Exit codes: 0 all scenarios agree, 1 a mismatch, 3 skipped (the real files were not found).
"""

from __future__ import annotations

import argparse
import copy
import importlib.util
import re
import sys
import types
from pathlib import Path
from typing import Any, Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DEMO_ROOT, EXIT_FAIL, EXIT_OK, EXIT_UNDECIDED  # noqa: E402
from hooks import decision_of, make_event, pre_tool_use as toy_hook  # noqa: E402
from state import Case, Workflow, validate as toy_validate  # noqa: E402

REAL_WORKFLOW = Path("ocr_eval_projects") / "src" / "ocr_eval_projects" / "case_workflow.py"
REAL_HOOK = Path("ocr_eval_projects") / "scripts" / "hooks" / "agent_hooks.py"

MESSAGE_CLASSES = [
    ("R01", "unknown phase step"), ("R02", "status must be one of"), ("R03", "track must be"),
    ("R04", "needs a choice and decided_by"), ("R05", "needs a reason"), ("R06", "no plan (p1_plan)"),
    ("R07", "plan is empty"), ("R08", "PR recorded but p3_pr_draft"), ("R09", "p4_dev_test done but p4_dev"),
    ("R10", "p7_uat_test done but p7_uat"), ("R11", "p8_dev_done:"), ("R12", "p8_notify done but"),
    ("R13", "approved_by is missing"), ("R14", "contract track"), ("R15", "intake/plan steps still pending"),
    ("R16", "closed case with pending"),
]


def find_real(root: Path | None) -> Path | None:
    candidates = [root] if root else list(DEMO_ROOT.parents)
    for base in candidates:
        if base and (base / REAL_WORKFLOW).exists() and (base / REAL_HOOK).exists():
            return base
    return None


def load_file(path: Path, name: str, stubs: dict[str, types.ModuleType]) -> types.ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    for key, value in stubs.items():
        sys.modules[key] = value
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def load_real(base: Path) -> tuple[types.ModuleType, types.ModuleType]:
    pkg = types.ModuleType("_realpkg")
    pkg.__path__ = []  # type: ignore[attr-defined]
    pin = types.ModuleType("_realpkg.dataset_pin")
    pin.pin_problem = lambda *a, **k: None  # type: ignore[attr-defined]
    parity = types.ModuleType("_realpkg.parity")
    parity.WORKSPACE_ROOT = Path(".")  # type: ignore[attr-defined]
    pkg.dataset_pin, pkg.parity = pin, parity  # type: ignore[attr-defined]
    stubs = {"_realpkg": pkg, "_realpkg.dataset_pin": pin, "_realpkg.parity": parity}
    workflow = load_file(base / REAL_WORKFLOW, "_realpkg.case_workflow", stubs)
    hook = load_file(base / REAL_HOOK, "_real_agent_hooks", {})
    return workflow, hook


def real_payload(record: dict[str, Any], real: types.ModuleType) -> dict[str, Any]:
    """The toy record seen by the real validator: steps the toy does not have are 'done', so only the toy's
    own steps can trigger rules."""
    payload = copy.deepcopy(record)
    payload.pop("user_events", None)
    phases = payload.get("phases") or {}
    if phases:
        for step in real.STEP_IDS:
            phases.setdefault(step, {"status": "done"})
        payload["phases"] = phases
    return payload


def classify(messages: list[str]) -> set[str]:
    out = set()
    for message in messages:
        out.add(next((rid for rid, key in MESSAGE_CLASSES if key in message), "?"))
    return out


def scenarios() -> list[tuple[str, Callable[[dict[str, Any]], None]]]:
    def phase(step: str, status: str, **kw: Any) -> Callable[[dict[str, Any]], None]:
        return lambda r: r["phases"].__setitem__(step, {"status": status, **kw})

    def combine(*fns: Callable[[dict[str, Any]], None]) -> Callable[[dict[str, Any]], None]:
        return lambda r: [fn(r) for fn in fns]

    early_done = combine(*[phase(s, "done") for s in ("p0_git", "p0_trace", "p0_classify", "p1_decisions", "p1_plan", "p1_approval")])
    return [
        ("clean new case", lambda r: None),
        ("R01 unknown step", lambda r: r["phases"].__setitem__("p9_x", {"status": "done"})),
        ("R02 invalid step status", phase("p0_git", "maybe")),
        ("R03 invalid track", lambda r: r.__setitem__("track", "weird")),
        ("R04 decision with an invalid decider", lambda r: r["decisions"].append({"key": "k", "choice": "c", "decided_by": "robot"})),
        ("R05 skip without a reason", phase("p0_trace", "skipped")),
        ("R05 n_a without a reason", phase("p0_trace", "n_a")),
        ("R05 skip with a placeholder reason (passes)", phase("p0_trace", "skipped", reason="n/a")),
        ("R06 runs before a plan", lambda r: r["runs"].append("RUN-001")),
        ("R07 plan step done, plan empty", phase("p1_plan", "done")),
        ("R08 PR before its draft", lambda r: r["prs"].append("PR-001")),
        ("R09 DEV test without DEV", phase("p4_dev_test", "done")),
        ("R10 UAT test without UAT", phase("p7_uat_test", "done")),
        ("R11 close-out without UAT test", phase("p8_dev_done", "done")),
        ("R12 notify without close-out", phase("p8_notify", "done")),
        ("R13 approval without approver", phase("p1_approval", "done")),
        ("advisory: approval with an approver label (passes)", combine(lambda r: r["plan"].update({"approved_by": "anyone", "variants": "v"}), phase("p1_approval", "done"))),
        ("advisory: no evidence on a step that has an evidence kind (passes)", phase("p0_trace", "done")),
        ("R14 contract track, decisions done, none recorded", combine(lambda r: r.__setitem__("track", "contract"), phase("p1_decisions", "done"))),
        ("R15 late status, early steps pending", lambda r: r.__setitem__("status", "pr_open")),
        ("R16 closed with pending steps", combine(early_done, lambda r: r["plan"].update({"approved_by": "x", "variants": "v"}), lambda r: r.__setitem__("status", "closed"))),
        ("legacy record without a checklist", lambda r: r.__setitem__("phases", {})),
    ]


def hook_pairs() -> list[tuple[str, str, Any, str, Any]]:
    """(label, toy tool, toy input, real tool, real input): ordinary classes only."""
    return [
        ("publishing work", "run_shell", {"command": "tgit push"}, "run_in_terminal", {"command": "git push origin x"}),
        ("discarding work (hard reset)", "run_shell", {"command": "tgit reset --hard"}, "run_in_terminal", {"command": "git reset --hard"}),
        ("hiding work (stash)", "run_shell", {"command": "tgit stash"}, "run_in_terminal", {"command": "git stash"}),
        ("skipping commit-time checks", "run_shell", {"command": "tgit commit --skip-hooks"}, "run_in_terminal", {"command": "git commit --no-verify"}),
        ("recursive forced delete", "run_shell", {"command": "tdel -rf scratch"}, "run_in_terminal", {"command": "rm -rf scratch"}),
        ("ticket-system write by tool name", "ticket_add_comment", {"ticket": "T-1"}, "mcp_x_addCommentToJiraIssue", {"ticket": "T-1"}),
        ("ordinary read", "run_shell", {"command": "tgit status"}, "run_in_terminal", {"command": "git status"}),
    ]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--real-root", type=Path, help="the workspace root that holds ocr_eval_projects/")
    args = p.parse_args(argv)
    base = find_real(args.real_root)
    if base is None:
        print("SKIPPED: the real ocr_eval_projects files were not found next to the demo (use --real-root)")
        return EXIT_UNDECIDED
    real_wf, real_hook = load_real(base)
    wf = Workflow.load()
    mismatches = 0
    print("Validator parity (toy rules vs the real validate_workflow; rule classes only, dataset pin not compared)")
    for name, mutate in scenarios():
        record = copy.deepcopy(Case.new("T-1", "accuracy", wf).record)
        mutate(record)
        toy = {p_.rule for p_ in toy_validate(record, wf)} - {"R17"}
        real = classify(real_wf.validate_workflow(real_payload(record, real_wf)))
        agree = toy == real
        mismatches += not agree
        print(f"  {'OK  ' if agree else 'DIFF'} {name:<62} toy={sorted(toy) or '-'} real={sorted(real) or '-'}")
    print("Hook parity (decision for ordinary command classes; real deny rules and Stop not called)")
    for label, ttool, tin, rtool, rin in hook_pairs():
        toy = decision_of(toy_hook(make_event(ttool, tin, branch="fix/a")))
        real_out = real_hook.pre_tool_use({"hook_event_name": "PreToolUse", "tool_name": rtool, "tool_input": rin})
        real = decision_of(real_out)
        agree = toy == real
        mismatches += not agree
        print(f"  {'OK  ' if agree else 'DIFF'} {label:<48} toy={toy} real={real}")
    print("PARITY: " + ("all agree" if not mismatches else f"{mismatches} difference(s)"))
    return EXIT_FAIL if mismatches else EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
