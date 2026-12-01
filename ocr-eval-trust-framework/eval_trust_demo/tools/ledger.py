#!/usr/bin/env python3
"""Ground-truth version ledger: a small, runnable model of the rules used in production. SIMULATION data only.

A version is its parent's ground truth plus an ordered list of change records.
Ground truth is only ever produced by `apply`, never edited by hand.

    python3 tools/ledger.py decide     --ticket TKT-2 --key title_typo --choice "fix the title"
    python3 tools/ledger.py new        --dataset-dir D --from v1.0 --to v1.1
    python3 tools/ledger.py add-change --dataset-dir D --version v1.1 --ticket TKT-2 ...
    python3 tools/ledger.py apply      --dataset-dir D --version v1.1
    python3 tools/ledger.py verify     --dataset-dir D --all
    python3 tools/ledger.py freeze     --dataset-dir D --version v1.1 --approved-by <name>
    python3 tools/ledger.py list | log --dataset-dir D

Operations (the same seven as the production ledger): set_if_blank, replace_exact, drop_column, add_column,
fill_from_file, replace_from_file, keep_documents. Every change states how many cells it expects to touch.

Exit codes: 0 ok, 1 a rule was violated (message on stderr), 2 bad usage.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    DEMO_ROOT, GT_REL, SIMULATION_TAG, SOURCES_REL, DemoError, banner, load_json, read_gt_text, render_gt,
    save_json, sha256_bytes, sha256_file,
)

# Public fields: only these may carry values into the ledger (git). The production list differs (other form).
PUBLIC_VALUE_FIELDS = frozenset({"currency", "docTitle"})
FREEZABLE = frozenset({"bu", "owner_rule"})  # a pipeline_probe alone can never freeze a version
TRIGGERS = ("bu_rule", "gt_error", "schema_change", "policy_change")
CONFIRMATIONS = ("bu", "owner_rule", "pipeline_probe")
OPS = ("set_if_blank", "replace_exact", "drop_column", "add_column", "fill_from_file", "replace_from_file", "keep_documents")
TICKET_RE = re.compile(r"^[A-Z][A-Z0-9]*-\d+$")
VERSION_RE = re.compile(r"^v\d+\.\d+$")
SCHEMA = "dataset-lineage-demo/v1"
LINEAGE = "lineage.json"
MANIFEST = "manifest.json"
DEFAULT_GATES = DEMO_ROOT / "gates.json"


class LedgerError(DemoError):
    pass


def vdir(dataset: Path, version: str) -> Path:
    return dataset / "versions" / version


def version_key(name: str) -> tuple[int, int]:
    major, minor = name[1:].split(".")
    return int(major), int(minor)


def all_versions(dataset: Path) -> list[str]:
    root = dataset / "versions"
    return sorted((p.name for p in root.iterdir() if p.is_dir() and VERSION_RE.match(p.name)), key=version_key)


def read_lineage(d: Path) -> dict | None:
    return load_json(d / LINEAGE)


def state(d: Path) -> str:
    lineage = read_lineage(d)
    return "legacy" if lineage is None else lineage["status"]


def changes_hash(changes: list[dict]) -> str:
    return sha256_bytes(json.dumps(changes, sort_keys=True, ensure_ascii=False).encode("utf-8"))


def skipped_columns(gates: Path | None) -> set[str]:
    return set((load_json(gates, {}) if gates else {}).get("skip_columns", []))


# ---------------------------------------------------------------- decisions


def find_decision(cases_dir: Path, ticket: str, key: str) -> dict | None:
    """A decision counts only when it is recorded as decided by the user (never by the agent)."""
    case = load_json(Path(cases_dir) / f"{ticket}.json", {"decisions": []})
    for item in case["decisions"]:
        if item.get("key") == key and item.get("decided_by") == "user":
            return item
    return None


# ---------------------------------------------------------------- change record rules


def validate_change(c: dict) -> None:
    """Shape rules of one change record (the demo copy of the production record model)."""
    if not TICKET_RE.match(c["ticket"]):
        raise LedgerError(f"bad ticket id: {c['ticket']}")
    if not c["change_id"].startswith(c["ticket"] + "-"):
        raise LedgerError("change_id must start with '<ticket>-'")
    if c["trigger"] not in TRIGGERS:
        raise LedgerError(f"trigger must be one of {list(TRIGGERS)}")
    if c["op"] not in OPS:
        raise LedgerError(f"op must be one of {list(OPS)}")
    if c["confirmation"]["kind"] not in CONFIRMATIONS or not c["confirmation"]["ref"]:
        raise LedgerError(f"confirmation needs a kind from {list(CONFIRMATIONS)} and a reference")
    if not c["reason"]:
        raise LedgerError("reason is required")
    if not isinstance(c["expect_changed"], int) or c["expect_changed"] < 0:
        raise LedgerError("expect_changed must be a number of cells, 0 or more")
    op, field = c["op"], c["field"]
    value, from_v, to_v = c.get("value"), c.get("from_value"), c.get("to_value")
    if op in ("set_if_blank", "replace_exact") and field not in PUBLIC_VALUE_FIELDS:
        raise LedgerError(
            f"field {field!r} is not public: values of customer-data fields must not reach the ledger "
            f"(allowed: {sorted(PUBLIC_VALUE_FIELDS)}); use add_column plus fill_from_file with a local source file")
    if op == "drop_column":
        if value is not None or from_v is not None or to_v is not None:
            raise LedgerError("drop_column takes no value, from_value or to_value")
    elif op == "add_column":
        if not c.get("label") or value is not None or from_v is not None or to_v is not None:
            raise LedgerError("add_column needs label only")
    elif op in ("fill_from_file", "replace_from_file"):
        if not c.get("source") or not c.get("source_sha256") or Path(c["source"]).name != c["source"]:
            raise LedgerError(f"{op} needs source (a bare file name) and source_sha256")
        if value is not None or from_v is not None or to_v is not None:
            raise LedgerError(f"{op} takes no value, from_value or to_value")
    elif op == "keep_documents":
        if field != "FileName" or not value or from_v is not None or to_v is not None:
            raise LedgerError("keep_documents needs field FileName and value (a file name pattern) only")
    elif op == "set_if_blank":
        if not value or from_v is not None or to_v is not None:
            raise LedgerError("set_if_blank needs value only")
    else:  # replace_exact
        if not from_v or not to_v or value is not None:
            raise LedgerError("replace_exact needs from_value and to_value only")


# ---------------------------------------------------------------- applying changes


def read_source_values(sources_dir: Path | None, change: dict) -> dict[str, str]:
    """FileName -> value of the change's field from the local source CSV (name and hash checked)."""
    name = change.get("source") or ""
    if sources_dir is None or not (sources_dir / name).is_file():
        raise LedgerError(f"{change['change_id']}: source file {name!r} not found under ground_truth/sources/")
    path = sources_dir / name
    if sha256_file(path) != change["source_sha256"]:
        raise LedgerError(f"{change['change_id']}: source file {name!r} does not match the recorded sha256")
    src_rows, _eol = read_gt_text(path)
    if change["field"] not in src_rows[1]:
        raise LedgerError(f"{change['change_id']}: source needs two header rows with FileName and {change['field']!r}")
    name_idx, value_idx = src_rows[1].index("FileName"), src_rows[1].index(change["field"])
    values: dict[str, str] = {}
    for row in src_rows[2:]:
        if len(row) > max(name_idx, value_idx) and row[value_idx].strip():
            values[row[name_idx]] = row[value_idx]
    return values


def apply_changes(rows: list[list[str]], changes: list[dict], sources_dir: Path | None = None) -> tuple[list[list[str]], list[int]]:
    """A copy of two-row-header ground truth with every change applied, plus the changed-cell count of each change."""
    if len(rows) < 2:
        raise LedgerError("ground truth needs two header rows")
    out = [list(r) for r in rows]
    counts: list[int] = []
    for ch in changes:
        cid, op = ch["change_id"], ch["op"]
        if op == "keep_documents":
            if "FileName" not in out[1]:
                raise LedgerError(f"{cid}: ground truth has no FileName column")
            name_idx = out[1].index("FileName")
            kept = [row for row in out[2:] if len(row) > name_idx and (ch.get("value") or "") in row[name_idx]]
            removed = len(out) - 2 - len(kept)
            if removed != ch["expect_changed"]:
                raise LedgerError(f"{cid}: expected {ch['expect_changed']} removed documents, would remove {removed}")
            if not kept:
                raise LedgerError(f"{cid}: no document matches {ch.get('value')!r}")
            out = [out[0], out[1], *kept]
            counts.append(removed)
            continue
        if op == "add_column":
            if ch["field"] in out[1]:
                raise LedgerError(f"{cid}: column {ch['field']!r} already exists")
            out[0].append(ch.get("label") or "")
            out[1].append(ch["field"])
            for row in out[2:]:
                row.extend([""] * (len(out[1]) - len(row)))
            changed = len(out) - 2
            if changed != ch["expect_changed"]:
                raise LedgerError(f"{cid}: expected {ch['expect_changed']} new cells, would add {changed}")
            counts.append(changed)
            continue
        if ch["field"] not in out[1]:
            raise LedgerError(f"{cid}: field {ch['field']!r} is not a ground-truth column")
        idx = out[1].index(ch["field"])
        if op == "drop_column":
            for row in out:
                if len(row) > idx:
                    del row[idx]
            changed = len(out) - 2
            if changed != ch["expect_changed"]:
                raise LedgerError(f"{cid}: expected {ch['expect_changed']} dropped cells, would drop {changed}")
            counts.append(changed)
            continue
        changed = 0
        if op in ("fill_from_file", "replace_from_file"):
            values = read_source_values(sources_dir, ch)
            name_idx = out[1].index("FileName") if "FileName" in out[1] else 0
            known = {row[name_idx] for row in out[2:] if len(row) > name_idx}
            unknown = sorted(set(values) - known)
            if unknown:
                raise LedgerError(f"{cid}: {len(unknown)} source file name(s) not in the ground truth")
            for row in out[2:]:
                if len(row) <= idx:
                    row.extend([""] * (idx + 1 - len(row)))
                if row[name_idx] not in values:
                    continue
                wanted = values[row[name_idx]]  # fill touches only blank cells; replace overwrites a differing cell
                if (op == "fill_from_file" and not row[idx].strip()) or (op == "replace_from_file" and row[idx] != wanted):
                    row[idx] = wanted
                    changed += 1
            word = "filled" if op == "fill_from_file" else "replaced"
            if changed != ch["expect_changed"]:
                raise LedgerError(f"{cid}: expected {ch['expect_changed']} {word} cells, would change {changed}")
            counts.append(changed)
            continue
        for row in out[2:]:
            if len(row) <= idx:
                row.extend([""] * (idx + 1 - len(row)))
            if op == "set_if_blank" and not row[idx].strip():
                row[idx] = ch["value"]
                changed += 1
            elif op == "replace_exact" and row[idx] == ch["from_value"]:
                row[idx] = ch["to_value"]
                changed += 1
        if changed != ch["expect_changed"]:
            raise LedgerError(f"{cid}: expected {ch['expect_changed']} changed cells, would change {changed}")
        counts.append(changed)
    return out, counts


def parent_dir(dataset: Path, lineage: dict) -> Path:
    if not lineage["parent"]:
        raise LedgerError("root versions have no parent to rebuild from")
    parent = vdir(dataset, lineage["parent"])
    if not parent.is_dir():
        raise LedgerError(f"parent version not found: {lineage['parent']}")
    return parent


def build(dataset: Path, name: str, lineage: dict) -> tuple[bytes, list[int]]:
    rows, eol = read_gt_text(parent_dir(dataset, lineage) / GT_REL)
    new_rows, counts = apply_changes(rows, lineage["changes"], vdir(dataset, name) / SOURCES_REL)
    return render_gt(new_rows, eol), counts


def require_draft(d: Path) -> dict:
    lineage = read_lineage(d)
    if lineage is None:
        raise LedgerError(f"{d.name} has no lineage.json (legacy version, read-only); create a child version")
    if lineage["status"] == "frozen":
        raise LedgerError(f"{d.name} is frozen and cannot change; create a child version")
    return lineage


# ---------------------------------------------------------------- verify


def verify_version(dataset: Path, name: str, cases_dir: Path | None = None) -> list[str]:
    d = vdir(dataset, name)
    lineage = read_lineage(d)
    if lineage is None:
        return []  # legacy: read-only history, nothing to rebuild
    errors: list[str] = []
    if lineage["version"] != name:
        errors.append(f"lineage version {lineage['version']!r} != folder {name!r}")
    if lineage["dataset"] != dataset.name:
        errors.append(f"lineage dataset {lineage['dataset']!r} != folder {dataset.name!r}")
    try:
        parent = parent_dir(dataset, lineage)
    except LedgerError as exc:
        return errors + [str(exc)]
    if state(parent) == "draft":
        errors.append(f"parent {lineage['parent']} is a draft")
    siblings = [v for v in all_versions(dataset) if (read_lineage(vdir(dataset, v)) or {}).get("parent") == lineage["parent"]]
    if len(siblings) > 1:  # DEMO extra: the production verify does not check this (new refuses a second child)
        errors.append(f"chain is not linear, {lineage['parent']} has several children {siblings}")
    gt_path = d / GT_REL
    if not gt_path.is_file():
        return errors + ["ground truth missing: run apply"]
    if not gt_path.read_bytes().startswith(b"\xef\xbb\xbf"):
        errors.append("ground_truth.csv must be UTF-8 with BOM (utf-8-sig): run apply")
    try:
        if build(dataset, name, lineage)[0] != gt_path.read_bytes():
            errors.append("ground truth is not reproducible from parent + changes (hand edit or stale): run apply")
    except LedgerError as exc:
        errors.append(str(exc))
    manifest = load_json(d / MANIFEST)
    if manifest is None:
        errors.append(f"{MANIFEST} missing: run apply")
    else:
        if manifest.get("gt_sha256") != sha256_file(gt_path):
            errors.append("manifest ground-truth hash does not match ground_truth.csv")
        if manifest.get("version") != lineage["version"]:
            errors.append("manifest version does not match lineage version")
    if lineage["status"] == "frozen" and lineage.get("frozen"):
        if lineage["frozen"]["gt_sha256"] != sha256_file(gt_path):
            errors.append("frozen ground-truth hash mismatch: the version was modified after freezing")
        if lineage["frozen"]["changes_sha256"] != changes_hash(lineage["changes"]):
            errors.append("frozen change-list hash mismatch: lineage.json was modified after freezing")
    if cases_dir is not None:
        for ch in lineage["changes"]:
            if find_decision(cases_dir, ch["decision"]["case"], ch["decision"]["key"]) is None:
                errors.append(f"{ch['change_id']}: decision {ch['decision']['key']!r} not found in case {ch['decision']['case']}")
    return errors


# ---------------------------------------------------------------- commands


def cmd_decide(args) -> None:
    path = args.cases_dir / f"{args.ticket}.json"
    case = load_json(path, {"ticket": args.ticket, "decisions": []})
    case["decisions"].append({"key": args.key, "choice": args.choice, "decided_by": args.decided_by})
    save_json(path, case)
    print(f"recorded decision {args.key!r} for {args.ticket} (decided by {args.decided_by})")


def cmd_new(args) -> None:
    if not VERSION_RE.match(args.to):
        raise LedgerError(f"version must look like v1.1, got {args.to!r}")
    parent = vdir(args.dataset_dir, args.from_)
    if not parent.is_dir():
        raise LedgerError(f"parent version not found: {args.from_}")
    if state(parent) == "draft":
        raise LedgerError(f"parent {args.from_} is a draft; freeze it first (chain must be built on frozen versions)")
    if vdir(args.dataset_dir, args.to).exists():
        raise LedgerError(f"version already exists: {args.to}")
    for v in all_versions(args.dataset_dir):
        if (read_lineage(vdir(args.dataset_dir, v)) or {}).get("parent") == args.from_:
            raise LedgerError(f"{args.from_} already has child {v}; the chain is linear, build on the newest version")
    child = vdir(args.dataset_dir, args.to)
    child.mkdir(parents=True)
    save_json(child / LINEAGE, {"schema": SCHEMA, "simulation": SIMULATION_TAG, "dataset": args.dataset_dir.name,
                                "version": args.to, "parent": args.from_, "status": "draft", "changes": []})
    print(f"created draft {args.to} from {args.from_}")


def cmd_add_change(args) -> None:
    d = vdir(args.dataset_dir, args.version)
    lineage = read_lineage(d)
    if lineage is None:
        raise LedgerError(f"{args.version} has no lineage.json (legacy version, read-only); create a child version")
    if find_decision(args.cases_dir, args.ticket, args.decision_key) is None:
        raise LedgerError(f"no user decision {args.decision_key!r} recorded for {args.ticket} "
                          f"(decision not found or not decided by the user; run `decide` first)")
    number = sum(1 for c in lineage["changes"] if c["ticket"] == args.ticket) + 1
    record = {"change_id": f"{args.ticket}-{number}", "ticket": args.ticket, "trigger": args.trigger,
              "decision": {"case": args.ticket, "key": args.decision_key, "by": "user"},
              "field": args.field, "op": args.op, "expect_changed": args.expect_changed,
              "confirmation": {"kind": args.confirmation_kind, "ref": args.confirmation_ref}, "reason": args.reason}
    for name, value in (("value", args.value), ("from_value", args.from_value), ("to_value", args.to_value),
                        ("label", args.label)):
        if value is not None:
            record[name] = value
    src = None
    if args.op in ("fill_from_file", "replace_from_file"):
        if not args.source:
            raise LedgerError(f"{args.op} needs --source <local csv>")
        src = Path(args.source)
        if not src.is_file():
            raise LedgerError(f"source file not found: {src}")
        record["source"], record["source_sha256"] = src.name, sha256_file(src)
    validate_change(record)
    lineage = require_draft(d)
    if args.op not in ("drop_column", "add_column", "keep_documents") and args.field in skipped_columns(args.gates):
        raise LedgerError(f"field {args.field!r} is in skip_columns of the policy: a change would score nothing")
    if src is not None:
        (d / SOURCES_REL).mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, d / SOURCES_REL / src.name)
    lineage["changes"].append(record)
    save_json(d / LINEAGE, lineage)
    print(f"recorded {record['change_id']} ({args.op} on {args.field}, expect {args.expect_changed})")


def cmd_apply(args) -> None:
    d = vdir(args.dataset_dir, args.version)
    lineage = require_draft(d)
    parent_dir(args.dataset_dir, lineage)
    for ch in lineage["changes"]:
        if find_decision(args.cases_dir, ch["decision"]["case"], ch["decision"]["key"]) is None:
            raise LedgerError(f"{ch['change_id']}: decision {ch['decision']['key']!r} missing in case {ch['decision']['case']}")
    data, counts = build(args.dataset_dir, args.version, lineage)
    (d / GT_REL).parent.mkdir(parents=True, exist_ok=True)
    (d / GT_REL).write_bytes(data)
    save_json(d / MANIFEST, {"simulation": SIMULATION_TAG, "version": args.version, "gt_sha256": sha256_bytes(data)})
    print(f"applied {len(lineage['changes'])} change(s), changed cells per change {counts}; gt sha256 {sha256_bytes(data)[:12]}")


def cmd_verify(args) -> None:
    names = all_versions(args.dataset_dir) if args.all else [args.version]
    errors: list[str] = []
    for name in names:
        found = verify_version(args.dataset_dir, name, args.cases_dir)
        errors += found
        print(f"{'FAIL' if found else 'ok  '} {name} ({state(vdir(args.dataset_dir, name))})")
    if errors:
        raise LedgerError("verify failed:\n  " + "\n  ".join(errors))


def cmd_freeze(args) -> None:
    d = vdir(args.dataset_dir, args.version)
    lineage = require_draft(d)
    if not args.approved_by.strip():
        raise LedgerError("approved_by is required")
    if not lineage["changes"]:
        raise LedgerError("nothing to freeze: no change records")
    weak = [c["change_id"] for c in lineage["changes"] if c["confirmation"]["kind"] not in FREEZABLE]
    if weak:
        raise LedgerError(f"cannot freeze: {weak} rest on pipeline_probe only; need bu or owner_rule confirmation")
    problems = verify_version(args.dataset_dir, args.version, args.cases_dir)
    if problems:
        raise LedgerError("cannot freeze, verify failed: " + "; ".join(problems))
    lineage["status"] = "frozen"
    lineage["frozen"] = {"approved_by": args.approved_by, "gt_sha256": sha256_file(d / GT_REL),
                         "changes_sha256": changes_hash(lineage["changes"])}
    save_json(d / LINEAGE, lineage)
    print(f"froze {args.version}, approved by {args.approved_by}")


def newest_frozen(dataset: Path) -> str | None:
    chain = [v for v in all_versions(dataset) if state(vdir(dataset, v)) in ("frozen", "legacy")]
    return chain[-1] if chain else None


def cmd_list(args) -> None:
    newest = newest_frozen(args.dataset_dir)
    print(f"{'version':8} {'status':8} {'parent':8} tickets")
    for v in all_versions(args.dataset_dir):
        lineage = read_lineage(vdir(args.dataset_dir, v))
        tickets = sorted({c["ticket"] for c in (lineage or {}).get("changes", [])})
        mark = "  <- newest frozen" if v == newest else ""
        print(f"{v:8} {state(vdir(args.dataset_dir, v)):8} {(lineage or {}).get('parent') or '-':8} {','.join(tickets) or '-'}{mark}")


def cmd_log(args) -> None:
    for v in all_versions(args.dataset_dir):
        lineage = read_lineage(vdir(args.dataset_dir, v))
        if lineage is None:
            print(f"{v} [legacy]")
            continue
        print(f"{v} [{lineage['status']}] parent={lineage['parent']}")
        for c in lineage["changes"]:
            print(f"  {c['change_id']} {c['trigger']} {c['field']} {c['op']} n={c['expect_changed']} "
                  f"confirmed={c['confirmation']['kind']}({c['confirmation']['ref']}) decision={c['decision']['key']}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cases-dir", type=Path, default=Path("cases"), help="where `decide` stores decisions (default ./cases)")
    p.add_argument("--gates", type=Path, default=DEFAULT_GATES, help="policy file with skip_columns (default gates.json)")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, fn, *flags):
        sp = sub.add_parser(name)
        sp.set_defaults(fn=fn)
        for flag, kw in flags:
            sp.add_argument(flag, **kw)
        return sp

    ds = ("--dataset-dir", {"type": Path, "required": True})
    add("decide", cmd_decide, ("--ticket", {"required": True}), ("--key", {"required": True}), ("--choice", {"required": True}),
        ("--decided-by", {"default": "user", "help": "only decisions decided by 'user' count"}))
    add("new", cmd_new, ds, ("--from", {"dest": "from_", "required": True}), ("--to", {"required": True}))
    add(
        "add-change", cmd_add_change, ds,
        ("--version", {"required": True}),
        ("--ticket", {"required": True}),
        ("--trigger", {"required": True, "choices": sorted(TRIGGERS)}),
        ("--decision-key", {"required": True}),
        ("--field", {"required": True}),
        ("--op", {"required": True, "choices": sorted(OPS)}),
        ("--value", {}),
        ("--from-value", {}),
        ("--to-value", {}),
        ("--label", {"help": "header label of a new column (add_column)"}),
        ("--source", {"help": "local CSV for fill_from_file / replace_from_file (copied; never committed)"}),
        ("--expect-changed", {"type": int, "required": True}),
        ("--confirmation-kind", {"required": True, "choices": sorted(CONFIRMATIONS)}),
        ("--confirmation-ref", {"required": True}),
        ("--reason", {"required": True}),
    )
    add("apply", cmd_apply, ds, ("--version", {"required": True}))
    add("verify", cmd_verify, ds, ("--version", {}), ("--all", {"action": "store_true"}))
    add("freeze", cmd_freeze, ds, ("--version", {"required": True}), ("--approved-by", {"required": True}))
    add("list", cmd_list, ds)
    add("log", cmd_log, ds)
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.cmd == "verify" and not (args.all or args.version):
        parser.error("verify needs --version or --all")
    banner()
    try:
        args.fn(args)
    except (DemoError, ValueError, FileNotFoundError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
