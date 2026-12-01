#!/usr/bin/env python3
"""Bugfix workflow demo: tours around the case tool. SIMULATION: invented tickets, no network, no tracker.

Run from the demo folder:  python3 -B tools/run_demo.py <command>
  workflow      the loaded workflow: phases, steps, approval flags, added-later steps, tracker gates
  rules         the validate rule classes (what a save refuses) and which workflow keys drive them
  scenarios     one small change to a clean record, per rule class, and the classes that fire
  datasets      the synthetic dataset ledgers and what pinning each version does
  legacy        write a legacy case (no checklist) into the work folder, to try `case.py checklist --init`
  walkthrough   one ticket from intake to a refused close, in a temporary folder (nothing is left behind)

Cases of the commands that write (legacy) go to projects/demo_project/cases unless DEMO_WORK is set.
Exit codes: 0 ok, 1 a scripted step did not behave as the story says, 2 bad usage.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import case as case_cli  # noqa: E402
import scenarios  # noqa: E402
from case_tool import case_workflow, cases, dataset_pin, paths  # noqa: E402
from case_tool.paths import BANNER, EXIT_OK, EXIT_REFUSED, EXIT_USAGE, ROOT  # noqa: E402
from case_tool.rule_classes import CLASSES  # noqa: E402


def table(rows: list[list[str]], headers: list[str]) -> str:
    cells = [headers] + [[str(c) for c in row] for row in rows]
    widths = [max(len(row[i]) for row in cells) for i in range(len(headers))]
    lines = []
    for number, row in enumerate(cells):
        lines.append("  ".join(cell.ljust(widths[i]) for i, cell in enumerate(row)).rstrip())
        if number == 0:
            lines.append("  ".join("-" * w for w in widths))
    return "\n".join(lines)


def cmd_workflow(_args: argparse.Namespace) -> int:
    wf = case_workflow.workflow()
    steps = case_workflow.steps()
    phases = list(dict.fromkeys(case_workflow.phase_of(s["id"]) for s in steps))
    flagged = sum(s["needs_approval"] for s in steps)
    later = set(case_workflow.added_later())
    print(BANNER)
    print(f"{len(phases)} phases, {len(steps)} steps, {flagged} flagged for approval. "
          f"Added-later steps: {', '.join(sorted(later, key=case_workflow.step_ids().index)) or '-'}.")
    rows = [[s["id"], case_workflow.phase_of(s["id"]), "approval" if s["needs_approval"] else "",
             "later" if s["id"] in later else ""] for s in steps]
    print(table(rows, ["step", "phase", "flag", "added"]))
    print(f"tracks: {', '.join(case_workflow.tracks())}")
    print(f"case statuses: {', '.join(case_workflow.statuses())}")
    print(f"root causes: {', '.join(case_workflow.root_causes())}")
    print("tracker sequence: " + " -> ".join(case_workflow.jira_sequence()))
    for gate in wf.get("jira_gates", []):
        print(f"tracker gate '{gate['status']}' needs done: {', '.join(gate['requires'])}")
    return EXIT_OK


def cmd_rules(_args: argparse.Namespace) -> int:
    print(BANNER)
    rows = [[rule_id, level, meaning] for rule_id, level, _pattern, meaning in CLASSES]
    rows.append(["requires:<a>><b>", "checklist", "step a cannot be done before step b (one class per pair in rules.done_requires)"])
    print(f"{len(rows)} classes of validate message (the last one stands for one class per pair of steps):")
    print(table(rows, ["class", "level", "what it refuses"]))
    rules = case_workflow.rules()
    print("pairs in this workflow: " + ", ".join(f"{a}>{b}" for a, bs in rules.get("done_requires", {}).items() for b in bs))
    print("Advisory, NOT enforced by any rule: that a human really approved (a name string passes), that a decision's "
          "decided_by is true, that evidence text is real, that owner_confirmed has a recorded decision behind it.")
    return EXIT_OK


def cmd_scenarios(_args: argparse.Namespace) -> int:
    print(BANNER)
    rows = []
    bad = 0
    for name, mutate, expected in scenarios.scenarios():
        got = scenarios.demo_classes(mutate)
        ok = got == set(expected)
        bad += not ok
        rows.append(["ok" if ok else "DIFF", name, ", ".join(sorted(got)) or "-"])
    print(table(rows, ["", "change to a clean record", "classes that fire"]))
    print(f"{len(rows)} scenarios, {bad} not as expected")
    return EXIT_REFUSED if bad else EXIT_OK


def cmd_datasets(_args: argparse.Namespace) -> int:
    print(BANNER)
    ledgers = dataset_pin.read_ledgers(ROOT)
    rows = [[d["dataset"], d["version"], d.get("parent") or "-", d["status"]] for d in ledgers]
    print(table(rows, ["dataset", "version", "parent", "status"]))
    print("Pinning a version (plan --dataset-version), with no dataset_version decision recorded:")
    for pin in ("form_alpha:v1", "form_alpha:v2", "form_beta:v1", "form_gamma:v1", "form_alpha"):
        message = dataset_pin.pin_problem(pin, [], ROOT)
        print(f"  {pin:<14} -> {'REFUSED: ' + message if message else 'accepted'}")
    return EXIT_OK


def cmd_legacy(args: argparse.Namespace) -> int:
    key = paths.load_project(args.project)["jira"]["project_key"]
    ticket = args.ticket or f"{key}-9"
    path = paths.case_dir(args.project, ticket) / "case.json"
    record = cases.default_case(args.project, key, ticket)
    record.pop("phases")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"legacy case {ticket} written (no phase checklist); try: case.py checklist {ticket}, then --init")
    return EXIT_OK


# (what to notice, case.py arguments, hide the checklist lines)
STORY: list[tuple[str, list[str], bool]] = [
    ("A new contract-ticket gets a case folder and a checklist of pending steps.",
     ["new", "TKT-1", "--environment", "prod", "--component", "invoice", "--item", "totalAmount"], True),
    ("next names the first mandatory step: git first.", ["next", "TKT-1"], True),
    ("A skip without a reason is refused; nothing is written.", ["step", "TKT-1", "p0_trace", "skipped"], True),
    ("A skip with a reason is accepted (the machine checks that a reason exists, not what it says).",
     ["step", "TKT-1", "p0_trace", "skipped", "--reason", "no trace exists for this job type"], True),
    ("Classify, then try to close the decisions step on the contract track with no decision recorded.",
     ["update", "TKT-1", "--root-cause", "config", "--track", "contract"], True),
    ("", ["step", "TKT-1", "p1_decisions", "done"], True),
    ("Record the decision (who decided is a label, not proof), then the step is accepted.",
     ["decide", "TKT-1", "empty_value", "--question", "Empty value: null or []?", "--choice", "null", "--decided-by", "user"], True),
    ("", ["step", "TKT-1", "p1_decisions", "done"], True),
    ("Pin an older frozen dataset version in the plan: refused, a newer frozen version exists and no decision names it.",
     ["plan", "TKT-1", "--variants", "baseline,candidate", "--documents", "5", "--repeats", "3", "--gates", "no regression",
      "--approver", "owner", "--dataset-version", "form_alpha:v1"], True),
    ("Record the decision to keep the older version; the plan is saved and the warning still names the newer one.",
     ["decide", "TKT-1", "dataset_version", "--question", "Pin v1 or the newer frozen v2?", "--choice",
      "keep v1: the ground truth of v2 is under review", "--decided-by", "user"], True),
    ("", ["plan", "TKT-1", "--variants", "baseline,candidate", "--documents", "5", "--repeats", "3", "--gates",
          "no regression", "--approver", "owner", "--dataset-version", "form_alpha:v1"], True),
    ("", ["step", "TKT-1", "p1_plan", "done", "--evidence", "plan written before any run"], True),
    ("The approval step cannot be marked done before an approver is named; then it can (a string is not an approval).",
     ["step", "TKT-1", "p1_approval", "done"], True),
    ("", ["plan", "TKT-1", "--approved-by", "owner"], True),
    ("", ["step", "TKT-1", "p1_approval", "done"], True),
    ("Order of work: a DEV test cannot be done before the DEV deploy; a late status needs the early steps.",
     ["step", "TKT-1", "p4_dev_test", "done"], True),
    ("", ["update", "TKT-1", "--status", "pr_open"], True),
    ("Resolve the early steps; the late status is accepted.",
     ["step", "TKT-1", "p0_git", "done", "--evidence", "ticket worktree created"], True),
    ("", ["step", "TKT-1", "p0_context", "done"], True),
    ("", ["step", "TKT-1", "p0_jira", "done"], True),
    ("", ["step", "TKT-1", "p0_config", "done", "--evidence", "config backup before"], True),
    ("", ["step", "TKT-1", "p0_classify", "done"], True),
    ("", ["update", "TKT-1", "--status", "pr_open"], True),
    ("A dataset candidate needs confirmed ground truth; the workspace owner can confirm it (owner_confirmed).",
     ["update", "TKT-1", "--feeding-status", "candidate"], True),
    ("", ["update", "TKT-1", "--expected-value-status", "owner_confirmed", "--feeding-status", "candidate"], True),
    ("The tracker gate only proposes a status; it needs DEV deploy, DEV test and the posted comment.",
     ["step", "TKT-1", "p4_dev", "done", "--evidence", "build and config live, read-back clean"], True),
    ("", ["step", "TKT-1", "p4_dev_test", "done", "--evidence", "JOB-A"], True),
    ("", ["step", "TKT-1", "p5_jira", "done"], True),
    ("Closing with pending steps is refused.", ["update", "TKT-1", "--status", "closed"], True),
    ("validate sees every case on disk: this one is consistent.", ["validate"], False),
]

KEEP = ("REFUSED", "  - ", "WARNING", "plan approved", "NEXT:", "JIRA: status gate")


def run_case(argv: list[str]) -> tuple[str, int]:
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = case_cli.main(argv)
    return buffer.getvalue().rstrip("\n"), code


def cmd_walkthrough(_args: argparse.Namespace) -> int:
    saved = {k: os.environ.get(k) for k in ("DEMO_WORK", "CASE_WORKFLOW")}
    os.environ.pop("CASE_WORKFLOW", None)
    print(BANNER)
    print("One ticket, in a temporary folder. Checklist lines are hidden; refusals, NEXT and tracker lines are shown.")
    try:
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["DEMO_WORK"] = tmp
            for note, argv, brief in STORY:
                if note:
                    print(f"\n# {note}")
                text, code = run_case(argv)
                if brief:
                    text = "\n".join(line for line in text.splitlines() if line.startswith(KEEP) or "case.json" in line)
                shown = " ".join(a if " " not in a else repr(a) for a in argv)
                print(f"$ python3 -B tools/case.py {shown}\n{text}\n[exit {code}]")
    finally:
        for key, value in saved.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
    return EXIT_OK


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--workflow", help="workflow JSON file (default: workflow.json)")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("workflow", "rules", "scenarios", "datasets", "walkthrough"):
        sub.add_parser(name)
    legacy = sub.add_parser("legacy")
    legacy.add_argument("ticket", nargs="?")
    legacy.add_argument("--project", default="demo_project")
    args = parser.parse_args(argv)
    if args.workflow:
        os.environ["CASE_WORKFLOW"] = str(Path(args.workflow).expanduser().resolve())
    try:
        return {"workflow": cmd_workflow, "rules": cmd_rules, "scenarios": cmd_scenarios, "datasets": cmd_datasets,
                "legacy": cmd_legacy, "walkthrough": cmd_walkthrough}[args.command](args)
    except case_workflow.WorkflowError as exc:
        print(f"workflow error: {exc}")
        return EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
