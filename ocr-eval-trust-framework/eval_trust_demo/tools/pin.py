#!/usr/bin/env python3
"""The newest-frozen pin check. SIMULATION datasets only.

A plan pins its ground truth as <dataset>:<version> (for example invoice_demo:v1.1). The check finds the
FROZEN versions that descend from the pinned version through parent links; unrelated branches and drafts are
ignored, so it fires only when a real successor exists. A pin with an older version needs a recorded
decision with the key 'dataset_version'; otherwise it is a problem.

    python3 tools/pin.py check --dataset-dir D --pin invoice_demo:v1.0 [--ticket TKT-2]

Mirrors ocr_eval_projects/dataset_pin.py as read (parse_pin, newer_frozen, pin_problem). In production the
check runs from the ticket tool (`case.py plan --dataset-version` and the validate rule); here it is a plain
command. check_parity.py compares this copy with the real one on temporary datasets.

Exit codes: 0 pin accepted, 1 pin problem, 2 bad usage.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import banner, load_json  # noqa: E402


def parse_pin(pin: str) -> tuple[str, str]:
    dataset, sep, version = (pin or "").partition(":")
    if not sep or not dataset or not version:
        raise ValueError("dataset_version must look like <dataset>:<version>, for example invoice_demo:v1.1")
    return dataset, version


def newer_frozen_from(ledgers: list[dict], dataset: str, pinned: str) -> list[str]:
    """Frozen versions of ``dataset`` that descend from ``pinned`` through parent links, sorted as text."""
    mine = [d for d in ledgers if d.get("dataset") == dataset]
    children: dict[str, list[str]] = {}
    status: dict[str, str] = {}
    for data in mine:
        children.setdefault(data.get("parent") or "", []).append(data["version"])
        status[data["version"]] = data.get("status", "")
    found: list[str] = []
    queue = list(children.get(pinned, []))
    while queue:
        version = queue.pop(0)
        if version in found:
            continue
        found.append(version)
        queue.extend(children.get(version, []))
    return sorted(version for version in found if status.get(version) == "frozen")


def read_ledgers(dataset_dir: Path) -> list[dict]:
    return [load_json(p) for p in sorted(Path(dataset_dir).glob("versions/*/lineage.json"))]


def newer_frozen(dataset_dir: Path, pinned: str) -> list[str]:
    return newer_frozen_from(read_ledgers(dataset_dir), Path(dataset_dir).name, pinned)


def pin_problem(pin: str | None, decisions: list[dict], ledgers: list[dict]) -> str | None:
    """A message when the pin is malformed, or an older version is pinned without a recorded decision."""
    if not pin:
        return None
    try:
        dataset, version = parse_pin(pin)
    except ValueError as exc:
        return str(exc)
    newer = newer_frozen_from(ledgers, dataset, version)
    if newer and not any(item.get("key") == "dataset_version" for item in decisions):
        return (f"plan pins {pin} but newer frozen version(s) exist: {', '.join(newer)}; "
                "show them to the user and record the decision with: ledger.py decide --ticket <T> --key dataset_version ...")
    return None


def cmd_check(args) -> int:
    ledgers = read_ledgers(args.dataset_dir)
    case = load_json(args.cases_dir / f"{args.ticket}.json", {"decisions": []}) if args.ticket else {"decisions": []}
    problem = pin_problem(args.pin, case["decisions"], ledgers)
    if problem:
        print(f"PIN PROBLEM: {problem}", file=sys.stderr)
        return 1
    try:
        newer = newer_frozen_from(ledgers, *parse_pin(args.pin))
    except ValueError:
        newer = []
    if newer:
        print(f"PIN OK: {args.pin} is older than {', '.join(newer)}, and the decision 'dataset_version' is recorded")
    else:
        print(f"PIN OK: no newer frozen version descends from {args.pin}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cases-dir", type=Path, default=Path("cases"))
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("--dataset-dir", type=Path, required=True)
    c.add_argument("--pin", required=True, help="<dataset>:<version>")
    c.add_argument("--ticket", help="the ticket whose recorded decisions are consulted")
    c.set_defaults(fn=cmd_check)
    args = p.parse_args(argv)
    banner()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
