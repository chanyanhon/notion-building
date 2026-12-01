#!/usr/bin/env python3
"""Optional parity check: does the demo agree with the REAL case checklist code? (SIMULATION records)

Safe by construction:
* The real `case_workflow.py`, `cases.py` and `dataset_pin.py` are loaded directly from their files under a stub
  package (the stub supplies the two modules they import and a temporary folder as the workspace root). Bytecode
  writing is switched off, so nothing is written next to the real files.
* Only pure functions are called, on records built in memory: step lists, jira_gate, next_step, checklist_lines,
  validate_case and the dataset pin functions. The demo's synthetic ledgers are copied into a temporary folder
  in the real layout; no real ledger and no real case is read, and nothing is written outside that folder.
* The real command line (`scripts/bugfix/case.py`) is only READ as text to list its commands.
* Not compared: the title and `how` texts (generic in the demo), the ground-truth update ledger, the
  promote/snapshot/classification commands, real dates, the git worktree itself.

Exit codes: 0 everything compared agrees, 1 at least one difference, 3 skipped (the real files were not found).
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse  # noqa: E402
import copy  # noqa: E402
import importlib.util  # noqa: E402
import os  # noqa: E402
import re  # noqa: E402
import shutil  # noqa: E402
import tempfile  # noqa: E402
import types  # noqa: E402
from pathlib import Path  # noqa: E402
from typing import Any  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.pop("CASE_WORKFLOW", None)

import scenarios  # noqa: E402
from case_tool import case_workflow as demo_wf, cases as demo_cases, dataset_pin as demo_pin  # noqa: E402
from case_tool.paths import EXIT_OK, EXIT_REFUSED, EXIT_SKIPPED, ROOT  # noqa: E402
from case_tool.rule_classes import classify  # noqa: E402

REAL_DIR = Path("ocr_eval_projects") / "src" / "ocr_eval_projects"
REAL_CLI = Path("ocr_eval_projects") / "scripts" / "bugfix" / "case.py"
NEEDED = ("case_workflow.py", "cases.py", "dataset_pin.py")

NOT_MIRRORED = [
    "titles and `how` texts of the steps (the demo's are generic and name no real script, account or profile)",
    "record field names job_uuid, form, field (the demo uses reference_id, component, item) and the schema name",
    "the ground-truth update ledger and the gt-update command (the step p6_gt_update exists, the ledger does not)",
    "the git worktree itself: the step p0_git exists; no git command is run",
    "promote, snapshot, materialize and the classification-dataset commands",
    "real dates (the demo writes a fixed toy date), and config_versions, deployments, retest, tuned_on fields",
    "anything that talks to a tracker, a cloud account, git or a model (the demo has none; it only prints the tracker status it would propose)",
]


def find_real(root: Path | None) -> Path | None:
    candidates = [root] if root else list(ROOT.parents)
    for base in candidates:
        if base and all((base / REAL_DIR / name).exists() for name in NEEDED):
            return base
    return None


def _load(path: Path, name: str, pkg: types.ModuleType) -> types.ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    setattr(pkg, name.rsplit(".", 1)[1], module)
    return module


def load_real(base: Path, workspace: Path) -> tuple[types.ModuleType, types.ModuleType, types.ModuleType, Any]:
    pkg = types.ModuleType("_realpkg")
    pkg.__path__ = []  # type: ignore[attr-defined]
    parity = types.ModuleType("_realpkg.parity")
    parity.WORKSPACE_ROOT = workspace  # type: ignore[attr-defined]
    gt = types.ModuleType("_realpkg.gt_updates")
    gt.entry_problems = lambda payload: []  # type: ignore[attr-defined]
    pkg.parity, pkg.gt_updates = parity, gt  # type: ignore[attr-defined]
    sys.modules.update({"_realpkg": pkg, "_realpkg.parity": parity, "_realpkg.gt_updates": gt})
    pin = _load(base / REAL_DIR / "dataset_pin.py", "_realpkg.dataset_pin", pkg)
    wf = _load(base / REAL_DIR / "case_workflow.py", "_realpkg.case_workflow", pkg)
    cs = _load(base / REAL_DIR / "cases.py", "_realpkg.cases", pkg)
    return wf, cs, pin, pkg


def unload() -> None:
    for name in [n for n in sys.modules if n == "_realpkg" or n.startswith("_realpkg.")]:
        del sys.modules[name]


def lay_out_ledgers(pin: types.ModuleType, workspace: Path) -> int:
    """Copy the demo ledgers into the folder layout the real glob expects (inside the temporary folder)."""
    parts = pin.LEDGER_GLOB.split("/")
    count = 0
    for src in sorted((ROOT / "datasets").glob("*/versions/*/lineage.json")):
        dataset, version = src.parent.parent.parent.name, src.parent.name
        names = iter(["sim", "sim", dataset, version])
        target = workspace.joinpath(*[next(names) if part == "*" else part for part in parts])
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, target)
        count += 1
    return count


def real_payload(record: dict[str, Any], real_cases: types.ModuleType) -> dict[str, Any]:
    payload = copy.deepcopy(record)
    if payload.get("schema") == demo_cases.CASE_SCHEMA:
        payload["schema"] = real_cases.CASE_SCHEMA
    payload.setdefault("gt_updates", [])
    return payload


class Report:
    def __init__(self) -> None:
        self.lines: list[str] = []
        self.differences = 0

    def section(self, title: str) -> None:
        self.lines.append(title)

    def check(self, label: str, ok: bool, detail: str = "") -> None:
        self.differences += not ok
        self.lines.append(f"  {'OK  ' if ok else 'DIFF'} {label}" + (f"  {detail}" if detail else ""))

    def info(self, text: str) -> None:
        self.lines.append(f"  {text}")


def marks(lines: list[str]) -> list[tuple[str, str, bool]]:
    out = []
    for line in lines:
        found = re.match(r"^\[(.)\] (\S+) ", line)
        assert found, line
        out.append((found.group(1), found.group(2), " [approval]" in line))
    return out


def phase_payloads(ids: list[str]) -> list[tuple[str, dict[str, Any]]]:
    def phases(**statuses: str) -> dict[str, Any]:
        return {"phases": {step: ({"status": statuses[step]} if step in statuses else {"status": "pending"}) for step in ids}}

    first_nine = {step: "done" for step in ids[:9]}
    all_done = {step: "done" for step in ids}
    without_notify = {**all_done, "p8_notify": "pending"}
    mixed = {"p0_git": "done", "p0_trace": "skipped", "p0_document": "n_a", "p1_approval": "done"}
    return [
        ("new case", phases()),
        ("first nine done", phases(**first_nine)),
        ("mixed statuses", phases(**mixed)),
        ("all done but the last", phases(**without_notify)),
        ("all done", phases(**all_done)),
        ("older case without the added-later steps",
         {"phases": {step: {"status": "done"} for step in ids if step not in demo_wf.added_later()}}),
        ("legacy case without a checklist", {}),
    ]


def run(base: Path) -> tuple[Report, int]:
    report = Report()
    with tempfile.TemporaryDirectory() as tmp:
        workspace = Path(tmp)
        wf, cs, pin, _pkg = load_real(base, workspace)
        try:
            ledgers = lay_out_ledgers(pin, workspace)
            real_steps = [step[0] for step in wf.PHASE_STEPS]
            demo_steps = list(demo_wf.step_ids())
            report.section(f"Structure (real: {len(real_steps)} steps; demo: {len(demo_steps)} steps)")
            report.check("step ids and their order", real_steps == demo_steps,
                         "" if real_steps == demo_steps else
                         f"only real: {sorted(set(real_steps) - set(demo_steps))} only demo: {sorted(set(demo_steps) - set(real_steps))}")
            real_phases = list(dict.fromkeys(step.split("_")[0] for step in real_steps))
            demo_phases = list(dict.fromkeys(demo_wf.phase_of(step) for step in demo_steps))
            report.check(f"phase order ({len(real_phases)} phases)", real_phases == demo_phases)
            real_flags = {step[0]: step[3] for step in wf.PHASE_STEPS}
            demo_flags = {step["id"]: step["needs_approval"] for step in demo_wf.steps()}
            flag_diff = sorted(s for s in real_flags if real_flags[s] != demo_flags.get(s))
            report.check(f"approval flags ({sum(real_flags.values())} flagged in the real list)", not flag_diff,
                         f"differ: {flag_diff}" if flag_diff else "")
            report.check("step statuses", tuple(wf.STEP_STATUSES) == tuple(demo_wf.STEP_STATUSES))
            report.check("deciders", tuple(wf.DECIDERS) == tuple(demo_wf.DECIDERS))
            report.check("tracks", tuple(wf.TRACKS) == demo_wf.tracks(), f"real={wf.TRACKS} demo={demo_wf.tracks()}")
            report.check("case statuses", tuple(cs.STATUSES) == demo_wf.statuses())
            report.check("root causes", tuple(cs.ROOT_CAUSES) == demo_wf.root_causes())
            report.check("confirmation levels (incl. owner_confirmed)",
                         tuple(cs.EXPECTED_VALUE_STATUS) == tuple(demo_cases.EXPECTED_VALUE_STATUS)
                         and tuple(cs.CONFIRMED_STATUS) == tuple(demo_cases.CONFIRMED_STATUS))
            report.check("dataset-feeding statuses", tuple(cs.FEEDING_STATUS) == tuple(demo_cases.FEEDING_STATUS))
            report.check("tracker status sequence", tuple(wf.JIRA_STATUS_SEQUENCE) == demo_wf.jira_sequence())
            report.check("late statuses", tuple(wf._LATE_STATUSES) == tuple(demo_wf.rules()["late_statuses"]))
            report.check("early steps that a late status needs", tuple(wf._EARLY_STEPS) == tuple(demo_wf.rules()["late_requires_resolved"]))
            report.check("added-later steps", set(wf._ADDED_LATER) == set(demo_wf.added_later()))
            report.check("legacy step ids", dict(wf.LEGACY_STEP_IDS) == demo_wf.rules()["legacy_step_ids"])
            migrated_real = wf.migrate_phases({"p4_uat": {"status": "done"}, "p6_close": {"status": "n_a", "reason": "x"}})
            migrated_demo = demo_wf.migrate_phases({"p4_uat": {"status": "done"}, "p6_close": {"status": "n_a", "reason": "x"}})
            report.check("legacy ids migrated on load", migrated_real == migrated_demo)

            report.section("Checklist behaviour (markers, next step, tracker gate)")
            for name, payload in phase_payloads(real_steps):
                real_marks = marks(wf.checklist_lines(payload)) if payload else []
                demo_marks = marks(demo_wf.checklist_lines(payload)) if payload else []
                report.check(f"markers [x] [-] [~] [ ] and [approval]: {name}", real_marks == demo_marks)
                real_next, demo_next = wf.next_step(payload), demo_wf.next_step(payload)
                same = (real_next is None and demo_next is None) or (
                    real_next is not None and demo_next is not None
                    and real_next["step"] == demo_next["step"] and real_next["needs_approval"] == demo_next["needs_approval"])
                report.check(f"next step: {name}", same,
                             f"real={real_next and real_next['step']} demo={demo_next and demo_next['step']}")
            gate_cases = [
                ("nothing done", {}),
                ("DEV deployed and tested, no comment", {"p4_dev": 1, "p4_dev_test": 1}),
                ("DEV tested and comment posted", {"p4_dev": 1, "p4_dev_test": 1, "p5_jira": 1}),
                ("close-out without UAT test", {"p8_dev_done": 1}),
                ("UAT test and close-out", {"p7_uat_test": 1, "p8_dev_done": 1}),
            ]
            for name, done in gate_cases:
                payload = {"phases": {step: {"status": "done"} for step in done}}
                real_gate, demo_gate = wf.jira_gate(payload), demo_wf.jira_gate(payload)
                report.check(f"tracker gate: {name}", real_gate == demo_gate, f"real={real_gate} demo={demo_gate}")

            report.section(f"Dataset pin ({ledgers} synthetic ledgers laid out in a temporary folder)")
            report.check("parse_pin on a good pin", pin.parse_pin("a:b") == demo_pin.parse_pin("a:b"))
            for bad in ("", "a", "a:", ":b"):
                try:
                    pin.parse_pin(bad)
                    real_fails = False
                except ValueError:
                    real_fails = True
                try:
                    demo_pin.parse_pin(bad)
                    demo_fails = False
                except ValueError:
                    demo_fails = True
                report.check(f"parse_pin refuses {bad!r}", real_fails and demo_fails)
            for dataset, version in (("form_alpha", "v1"), ("form_alpha", "v2"), ("form_beta", "v1"), ("form_gamma", "v1")):
                real_newer = pin.newer_frozen(dataset, version, workspace)
                demo_newer = demo_pin.newer_frozen(dataset, version, ROOT)
                report.check(f"newer frozen versions of {dataset}:{version}", real_newer == demo_newer,
                             f"real={real_newer} demo={demo_newer}")

            all_scenarios = scenarios.scenarios()
            report.section(f"Validate scenarios ({len(all_scenarios)} records: rule classes that fire)")
            unmatched = 0
            for name, mutate, _expected in all_scenarios:
                record = copy.deepcopy(scenarios.base_record())
                mutate(record)
                demo_classes = classify(demo_cases.validate_case(record, ROOT))
                real_classes = classify(cs.validate_case(real_payload(record, cs)))
                unmatched += "?" in real_classes
                report.check(name, demo_classes == real_classes,
                             f"demo={sorted(demo_classes) or '-'} real={sorted(real_classes) or '-'}")
            if unmatched:
                report.info(f"{unmatched} real message(s) matched no rule class ('?'): extend case_tool/rule_classes.py")
        finally:
            unload()
    return report, len(real_steps)


def cli_commands(base: Path) -> tuple[list[str], list[str]]:
    text = (base / REAL_CLI).read_text(encoding="utf-8")
    real_cmds = sorted(set(re.findall(r'sub\.add_parser\("([a-z-]+)"', text)))
    demo_cmds = {"new", "update", "show", "list", "validate", "next", "checklist", "step", "plan", "decide"}
    return [c for c in real_cmds if c in demo_cmds], [c for c in real_cmds if c not in demo_cmds]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--real-root", type=Path, help="the workspace root that holds ocr_eval_projects/")
    args = parser.parse_args(argv)
    base = find_real(args.real_root)
    if base is None:
        print("SKIPPED: the real ocr_eval_projects files were not found next to the demo (use --real-root)")
        return EXIT_SKIPPED
    print("Parity: demo vs the real checklist code (read-only, in process; SIMULATION records)")
    print(f"Real files: {REAL_DIR}/{{{','.join(n[:-3] for n in NEEDED)}}}.py")
    report, _ = run(base)
    print("\n".join(report.lines))
    mirrored, missing = cli_commands(base)
    print("Commands of the real case.py")
    print(f"  mirrored by the demo:   {', '.join(mirrored)}")
    print(f"  not mirrored (listed):  {', '.join(missing)}")
    print("Not compared, by design")
    for item in NOT_MIRRORED:
        print(f"  - {item}")
    print("PARITY: " + ("all agree" if not report.differences else f"{report.differences} difference(s)"))
    return EXIT_REFUSED if report.differences else EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
