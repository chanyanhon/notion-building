#!/usr/bin/env python3
"""Create, update, show, list and validate ticket cases (case.json), and drive the checklist. SIMULATION toy.

Run from anywhere:  python3 -B tools/case.py [--project demo_project] [--workflow <file>] <command> ...

Exit codes: 0 ok or PASS, 1 a rule refused the change (nothing was written) or validate found problems,
2 bad usage, unknown case or project, or a broken workflow file.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from case_tool import case_workflow, cases, dataset_pin, paths  # noqa: E402
from case_tool.paths import EXIT_OK, EXIT_REFUSED, EXIT_USAGE  # noqa: E402

_NEEDS_CASE = {"update", "show", "next", "checklist", "step", "plan", "decide"}


def _workflow_command(args: argparse.Namespace) -> int:
    path = cases.case_dir(args.project, args.ticket) / "case.json"
    payload = cases.load_case(path)
    if args.command == "checklist" and args.init and not payload.get("phases"):
        payload["phases"] = case_workflow.default_phases()
        cases.save_case(path, payload)
    elif args.command == "step":
        cases.save_case(path, case_workflow.set_step(payload, args.step, args.status, args.reason, args.evidence))
    elif args.command == "plan":
        cases.save_case(path, case_workflow.set_plan(
            payload, variants=args.variants, documents=args.documents, repeats=args.repeats, gates=args.gates,
            approver=args.approver, approved_by=args.approved_by, dataset_version=args.dataset_version))
        if args.dataset_version:
            dataset, version = dataset_pin.parse_pin(args.dataset_version)
            newer = dataset_pin.newer_frozen(dataset, version)
            if newer:
                print(f"WARNING: newer frozen version(s) of {dataset}: {', '.join(newer)}; show them to the user and "
                      "record: case.py decide <T> dataset_version --question ... --choice ... --decided-by user")
        if args.approved_by:
            approval = case_workflow.rules().get("approval_step")
            if approval:
                print(f"plan approved; also run: case.py step <T> {approval} done")
    elif args.command == "decide":
        cases.save_case(path, case_workflow.add_decision(
            payload, args.key, args.question, args.choice, args.decided_by))
    payload = cases.load_case(path)
    if not payload.get("phases"):
        print(f"{args.ticket} has no phase checklist (legacy case); run: case.py checklist {args.ticket} --init")
        return EXIT_OK
    print(f"{payload['ticket']}  status={payload['status']}  track={payload.get('track')}  "
          f"component={payload.get('component')}  item={payload.get('item')}")
    print("\n".join(case_workflow.checklist_lines(payload)))
    for decision in payload.get("decisions", []):
        print(f"decision {decision['key']}: {decision['choice']} (by {decision['decided_by']})")
    sequence = case_workflow.jira_sequence()
    if sequence:
        gate = case_workflow.jira_gate(payload)
        print("JIRA: status gate " + (f"'{gate['status']}'" if gate else "none yet")
              + " (propose only; changing the tracker needs the user's approval)")
        print("JIRA sequence (no skipping, one step at a time): " + " -> ".join(sequence))
    upcoming = case_workflow.next_step(payload)
    if upcoming is None:
        print("NEXT: every step is resolved")
    else:
        stop = "  STOP: ask the user for approval first" if upcoming["needs_approval"] else ""
        print(f"NEXT: {upcoming['step']} - {upcoming['title']}{stop}\n  how: {upcoming['how']}")
    return EXIT_OK


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", default="demo_project")
    parser.add_argument("--workflow", help="workflow JSON file (default: workflow.json in the repo root, "
                        "or the CASE_WORKFLOW environment variable)")
    sub = parser.add_subparsers(dest="command", required=True)

    new = sub.add_parser("new", help="create a case")
    new.add_argument("ticket")
    new.add_argument("--environment", default="unknown")
    new.add_argument("--reference-id", help="job id, request id or log id of the failing case")
    new.add_argument("--component", help="free label, for example the product or document type")
    new.add_argument("--item", help="free label, for example the field or feature affected")

    update = sub.add_parser("update", help="update a case (prs/runs/notes are appended)")
    update.add_argument("ticket")
    update.add_argument("--status", choices=case_workflow.statuses())
    update.add_argument("--root-cause", choices=case_workflow.root_causes())
    update.add_argument("--track", choices=case_workflow.tracks())
    update.add_argument("--expected-value-status", choices=cases.EXPECTED_VALUE_STATUS,
                        help="confirmation level of the expected value (owner_confirmed needs a recorded decision)")
    update.add_argument("--regression-pack", choices=("yes", "no"))
    update.add_argument("--feeding-status", choices=cases.FEEDING_STATUS)
    update.add_argument("--environment")
    update.add_argument("--reference-id")
    update.add_argument("--component")
    update.add_argument("--item")
    update.add_argument("--pr", action="append", help="PR id or URL")
    update.add_argument("--run", action="append", help="experiment or test run id")
    update.add_argument("--note", action="append")

    show = sub.add_parser("show", help="print one case")
    show.add_argument("ticket")
    sub.add_parser("list", help="list cases as a board")
    sub.add_parser("validate", help="validate every case")
    nxt = sub.add_parser("next", help="show the checklist and the next mandatory step")
    nxt.add_argument("ticket")
    chk = sub.add_parser("checklist", help="print the checklist and the next step; --init adds one to a legacy case")
    chk.add_argument("ticket")
    chk.add_argument("--init", action="store_true")
    step = sub.add_parser("step", help="mark a checklist step done, skipped, n_a or pending")
    step.add_argument("ticket")
    step.add_argument("step", choices=case_workflow.step_ids())
    step.add_argument("status", choices=case_workflow.STEP_STATUSES)
    step.add_argument("--reason", help="required for skipped and n_a")
    step.add_argument("--evidence", help="run id, job id, commit, file path (never document or customer values)")
    plan = sub.add_parser("plan", help="write or approve the plan")
    plan.add_argument("ticket")
    plan.add_argument("--variants")
    plan.add_argument("--documents")
    plan.add_argument("--repeats", type=int)
    plan.add_argument("--gates")
    plan.add_argument("--approver")
    plan.add_argument("--approved-by")
    plan.add_argument("--dataset-version", help="pinned dataset version as <dataset>:<version>; the save is refused "
                      "if a newer frozen version exists and no dataset_version decision is recorded")
    decide = sub.add_parser("decide", help="record a decision that affects consumers or the requester")
    decide.add_argument("ticket")
    decide.add_argument("key")
    decide.add_argument("--question", required=True)
    decide.add_argument("--choice", required=True)
    decide.add_argument("--decided-by", required=True, choices=case_workflow.DECIDERS)
    return parser


def _run(args: argparse.Namespace) -> int:
    jira_project = paths.load_project(args.project)["jira"]["project_key"]
    if args.command in _NEEDS_CASE and not (cases.case_dir(args.project, args.ticket) / "case.json").exists():
        print(f"no case for {args.ticket} in {args.project}; create it first: "
              f"case.py --project {args.project} new {args.ticket} --environment <env> --component <x> --item <y>")
        return EXIT_USAGE
    if args.command == "new":
        print(cases.new_case(args.project, jira_project, args.ticket, environment=args.environment,
                             reference_id=args.reference_id, component=args.component, item=args.item).parent.name
              + "/case.json created")
    elif args.command == "update":
        path = cases.case_dir(args.project, args.ticket) / "case.json"
        feeding = {"status": args.feeding_status} if args.feeding_status else None
        cases.update_case(path, status=args.status, root_cause=args.root_cause, track=args.track,
                          expected_value_status=args.expected_value_status,
                          regression_pack=None if args.regression_pack is None else args.regression_pack == "yes",
                          dataset_feeding=feeding, environment=args.environment, reference_id=args.reference_id,
                          component=args.component, item=args.item, prs=args.pr, runs=args.run, notes=args.note)
        print(f"{args.ticket}/case.json updated")
    elif args.command in ("next", "checklist", "step", "plan", "decide"):
        return _workflow_command(args)
    elif args.command == "show":
        print(json.dumps(cases.load_case(cases.case_dir(args.project, args.ticket) / "case.json"),
                         indent=2, ensure_ascii=False))
    elif args.command == "list":
        for case in cases.list_cases(args.project):
            print(f"{case['ticket']:<10} {str(case['status']):<18} {str(case['environment']):<8} "
                  f"{str(case['root_cause']):<16} component={case['component']} item={case['item']} "
                  f"prs={len(case['prs'])} regression={case['regression_pack']}")
    else:
        failed = 0
        for case in cases.list_cases(args.project):
            problems = cases.validate_case(case)
            for problem in problems:
                print(f"[{case['ticket']}] {problem}")
            failed += bool(problems)
        print("PASS" if not failed else "FAIL")
        return EXIT_REFUSED if failed else EXIT_OK
    return EXIT_OK


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    # --workflow must be known before the step ids are read (they become the allowed values of `step`).
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--workflow")
    known, _ = pre.parse_known_args(argv)
    if known.workflow:
        os.environ["CASE_WORKFLOW"] = str(Path(known.workflow).expanduser().resolve())
    try:
        args = build_parser().parse_args(argv)
        return _run(args)
    except case_workflow.WorkflowError as exc:
        print(f"workflow error: {exc}")
        return EXIT_USAGE
    except FileNotFoundError as exc:
        print(str(exc))
        return EXIT_USAGE
    except cases.CaseError as exc:
        print("REFUSED: nothing was written")
        for problem in exc.problems:
            print(f"  - {problem}")
        return EXIT_REFUSED
    except ValueError as exc:
        print(f"REFUSED: {exc}")
        return EXIT_REFUSED


if __name__ == "__main__":
    raise SystemExit(main())
