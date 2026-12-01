#!/usr/bin/env python3
"""Optional parity check: do the demo's rules behave like the REAL code? (SIMULATION data only)

The real modules are loaded read-only, directly from their files (no bytecode is written, nothing else is
executed, no network, no git, no cloud) and run on temporary SYNTHETIC folders. For every area the demo
copy and the real code receive the same input and the outcomes are compared:

  1. ledger vocabulary   op names, trigger names, confirmation kinds, freezable kinds, ticket and version patterns
  2. ledger ops          apply_changes for all seven ops: resulting rows, changed-cell counts and error text
  3. change records      which records are accepted and which are refused (shape rules)
  4. ledger status rules new / add / apply / verify / freeze flows on a temporary dataset: what is refused
                         (second child, missing or agent-made decision, probe-only freeze, frozen edits,
                         hand-edited ground truth, missing BOM, edited change list, skipped fields)
  5. pin check           newer frozen descendants and pin problems (real dataset_pin.py)
  6. comparability       the six-item context and the verdicts PASS / NOT_COMPARABLE / UNAVAILABLE
  7. canonical compare   canonicalize, match tiers and counts (real confidence/scorer.py)
  8. variance            majority-vote stability on demo runs and hand-made edge cases (real variance analyzer)

It does NOT compare: the gate rules of abgate.py (a demo choice, no real counterpart), message wording outside
the ops section, the production file layout (input copy, MLflow manifest, dates), the production list of public
fields, or the deployed service comparator (it has a 'normalised' tier this demo lacks). KNOWN DIFFERENCES are
printed at the end; they are read from the code, not probed.

Needs the real repository next to the demo (found by walking up from this folder, or --real-root) and the
`pydantic` package for sections 2 to 4 (the real ledger uses it). A section that cannot run is reported as
SKIPPED; the exit code is then 3 unless a mismatch was found.

Exit codes: 0 every compared check agrees, 1 a mismatch, 3 skipped (real code or pydantic missing).
"""

from __future__ import annotations

import argparse
import contextlib
import importlib
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import types
import typing
from pathlib import Path
from typing import Any, Callable

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import comparability as demo_comp  # noqa: E402
import common  # noqa: E402
import ledger as demo_ledger  # noqa: E402
import pin as demo_pin  # noqa: E402
import synth  # noqa: E402
import variance as demo_var  # noqa: E402
from common import DEMO_ROOT, EXIT_FAIL, EXIT_OK, EXIT_UNDECIDED, render_gt, sha256_file  # noqa: E402

REAL_MARKER = Path("ocr_eval_mlflow") / "src" / "ocr_eval_mlflow" / "datasets" / "lineage.py"


class Real:
    """The real modules, loaded read-only. Attributes are None when a module could not be loaded."""

    def __init__(self, root: Path):
        self.root = root
        self.lineage = self.pin = self.comp = self.scorer = self.variance = None
        self.skipped: dict[str, str] = {}
        self._added: list[str] = []

    def _file_module(self, name: str, rel: str):
        path = self.root / rel
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        self._added.append(name)
        spec.loader.exec_module(module)
        return module

    def _stub_package(self, name: str, path: Path) -> None:
        stub = types.ModuleType(name)
        stub.__path__ = [str(path)]
        sys.modules[name] = stub
        self._added.append(name)

    def load(self) -> "Real":
        mlflow = self.root / "ocr_eval_mlflow" / "src" / "ocr_eval_mlflow"
        steps: list[tuple[str, Callable[[], Any]]] = [
            ("lineage", lambda: self._file_module("real_lineage", "ocr_eval_mlflow/src/ocr_eval_mlflow/datasets/lineage.py")),
            ("scorer", lambda: self._file_module("real_scorer", "ocr_eval_mlflow/src/ocr_eval_mlflow/confidence/scorer.py")),
            ("comp", lambda: self._file_module("real_comparability",
                                               "ocr_eval_workbench/src/ocr_eval_workbench/catalog/comparability.py")),
        ]
        for attr, fn in steps:
            try:
                setattr(self, attr, fn())
            except Exception as exc:  # noqa: BLE001 - report, never crash the whole check
                self.skipped[attr] = f"{type(exc).__name__}: {exc}"
        try:
            self._stub_package("ocr_eval_projects", self.root / "ocr_eval_projects" / "src" / "ocr_eval_projects")
            self.pin = importlib.import_module("ocr_eval_projects.dataset_pin")
        except Exception as exc:  # noqa: BLE001
            self.skipped["pin"] = f"{type(exc).__name__}: {exc}"
        try:
            self._stub_package("ocr_eval_mlflow", mlflow)
            self._stub_package("ocr_eval_mlflow.variance", mlflow / "variance")
            self.variance = importlib.import_module("ocr_eval_mlflow.variance.analyzer")
            self.variance_models = importlib.import_module("ocr_eval_mlflow.variance.models")
        except Exception as exc:  # noqa: BLE001
            self.skipped["variance"] = f"{type(exc).__name__}: {exc}"
        return self

    def close(self) -> None:
        for name in list(sys.modules):
            if name in self._added or name.startswith(("ocr_eval_projects.", "ocr_eval_mlflow.")):
                sys.modules.pop(name, None)


def find_real(explicit: str | None) -> Path | None:
    candidates = [Path(explicit)] if explicit else []
    candidates += list(DEMO_ROOT.parents)
    return next((c for c in candidates if (c / REAL_MARKER).is_file()), None)


# ---------------------------------------------------------------- result collection


class Results:
    def __init__(self) -> None:
        self.rows: list[tuple[str, str, Any, Any, bool]] = []
        self.skipped: list[tuple[str, str]] = []

    def add(self, section: str, name: str, demo: Any, real: Any, agree: bool | None = None) -> None:
        self.rows.append((section, name, demo, real, demo == real if agree is None else agree))

    def skip(self, section: str, why: str) -> None:
        self.skipped.append((section, why))

    @property
    def mismatches(self) -> list[tuple[str, str, Any, Any, bool]]:
        return [r for r in self.rows if not r[4]]


def quiet(fn: Callable[..., Any], *args: Any) -> Any:
    """Call a demo CLI without its output."""
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return fn(*args)


# ---------------------------------------------------------------- 1. vocabulary


def check_vocabulary(real: Real, res: Results) -> None:
    lg = real.lineage
    sec = "1 vocabulary"
    change_fields = lg.Change.model_fields
    res.add(sec, "op names", sorted(demo_ledger.OPS), sorted(typing.get_args(change_fields["op"].annotation)))
    res.add(sec, "trigger names", sorted(demo_ledger.TRIGGERS), sorted(typing.get_args(change_fields["trigger"].annotation)))
    res.add(sec, "confirmation kinds", sorted(demo_ledger.CONFIRMATIONS),
            sorted(typing.get_args(lg.Confirmation.model_fields["kind"].annotation)))
    res.add(sec, "kinds that can freeze", sorted(demo_ledger.FREEZABLE), sorted(lg.FREEZABLE_CONFIRMATIONS))
    res.add(sec, "ticket pattern", demo_ledger.TICKET_RE.pattern, lg.TICKET_RE.pattern)
    res.add(sec, "version pattern", demo_ledger.VERSION_RE.pattern, lg.VERSION_RE.pattern)
    res.add(sec, "ground-truth path", str(common.GT_REL), str(lg.GROUND_TRUTH_REL))
    res.add(sec, "sources path", str(common.SOURCES_REL), str(lg.SOURCES_REL))


# ---------------------------------------------------------------- 2. ops


def _record(n: int, op: str, field: str, expect: int, **extra: Any) -> dict[str, Any]:
    rec: dict[str, Any] = {
        "change_id": f"TKT-1-{n}", "ticket": "TKT-1", "trigger": "gt_error",
        "decision": {"case": "TKT-1", "key": "k", "by": "user", "date": "2000-01-01"},
        "field": field, "op": op, "expect_changed": expect,
        "confirmation": {"kind": "owner_rule", "ref": "r"}, "reason": "parity probe"}
    rec.update({k: v for k, v in extra.items() if v is not None})
    return rec


def _fixture_rows(public: str) -> list[list[str]]:
    docs = ["DOC_001", "DOC_002", "DOC_003", "DOC_004", "DOC_005", "DOC_006"]
    values = ["", "A", "", "B", "A", ""]
    return [["File name", "Public", "Other"], ["FileName", public, "other"]] + [[d, v, ""] for d, v in zip(docs, values)]


def _write_source(path: Path, rows: list[tuple[str, str]]) -> str:
    path.write_bytes(render_gt([["File name", "Other"], ["FileName", "other"], *[[d, v] for d, v in rows]]))
    return sha256_file(path)


def check_ops(real: Real, res: Results) -> None:
    lg = real.lineage
    sec = "2 ops"
    pub = sorted(lg.PUBLIC_VALUE_FIELDS)[0]
    tmp = Path(tempfile.mkdtemp(prefix="trust_parity_ops_"))
    try:
        src = tmp / "sources"
        src.mkdir()
        h_fill = _write_source(src / "fill.csv", [("DOC_001", "x1"), ("DOC_003", "x3"), ("DOC_005", "")])
        h_repl = _write_source(src / "repl.csv", [("DOC_001", "y1"), ("DOC_003", "x3")])
        h_unknown = _write_source(src / "unknown.csv", [("DOC_999", "z")])
        # each case: label, list of (op, field key, expect, extras)
        cases: list[tuple[str, list[tuple[str, str, int, dict]]]] = [
            ("set_if_blank fills blanks", [("set_if_blank", "pub", 3, {"value": "Z"})]),
            ("set_if_blank wrong count", [("set_if_blank", "pub", 2, {"value": "Z"})]),
            ("replace_exact", [("replace_exact", "pub", 2, {"from_value": "A", "to_value": "B"})]),
            ("replace_exact wrong count", [("replace_exact", "pub", 1, {"from_value": "A", "to_value": "B"})]),
            ("drop_column", [("drop_column", "other", 6, {})]),
            ("drop_column wrong count", [("drop_column", "other", 5, {})]),
            ("unknown field", [("drop_column", "missing", 6, {})]),
            ("add_column", [("add_column", "newcol", 6, {"label": "New"})]),
            ("add_column twice", [("add_column", "other", 6, {"label": "New"})]),
            ("add_column wrong count", [("add_column", "newcol", 5, {"label": "New"})]),
            ("fill_from_file", [("fill_from_file", "other", 2, {"source": "fill.csv", "source_sha256": h_fill})]),
            ("fill_from_file wrong count", [("fill_from_file", "other", 3, {"source": "fill.csv", "source_sha256": h_fill})]),
            ("fill_from_file bad hash", [("fill_from_file", "other", 2, {"source": "fill.csv", "source_sha256": "0" * 64})]),
            ("fill_from_file missing file", [("fill_from_file", "other", 2, {"source": "nope.csv", "source_sha256": h_fill})]),
            ("fill_from_file unknown documents", [("fill_from_file", "other", 1, {"source": "unknown.csv", "source_sha256": h_unknown})]),
            ("fill then replace", [("fill_from_file", "other", 2, {"source": "fill.csv", "source_sha256": h_fill}),
                                   ("replace_from_file", "other", 1, {"source": "repl.csv", "source_sha256": h_repl})]),
            ("keep_documents", [("keep_documents", "FileName", 5, {"value": "DOC_001"})]),
            ("keep_documents wrong count", [("keep_documents", "FileName", 4, {"value": "DOC_001"})]),
            ("keep_documents no match", [("keep_documents", "FileName", 6, {"value": "NOPE"})]),
            ("add, fill, drop in one version", [("add_column", "newcol", 6, {"label": "New"}),
                                                ("drop_column", "other", 6, {}),
                                                ("set_if_blank", "pub", 3, {"value": "Z"})]),
        ]
        for label, steps in cases:
            outcomes = []
            for side in ("demo", "real"):
                public = "currency" if side == "demo" else pub
                rows = _fixture_rows(public)
                key = {"pub": public, "other": "other", "newcol": "newcol", "missing": "missing", "FileName": "FileName"}
                records = [_record(i + 1, op, key[f], exp, **extra) for i, (op, f, exp, extra) in enumerate(steps)]
                try:
                    if side == "demo":
                        out, counts = demo_ledger.apply_changes(rows, records, src)
                    else:
                        out, counts = lg.apply_changes(rows, [lg.Change(**r) for r in records], src)
                    outcomes.append(("ok", [["<pub>" if c == public else c for c in r] for r in out], counts))
                except Exception as exc:  # noqa: BLE001 - the error text is part of the comparison
                    outcomes.append(("error", str(exc).replace(public, "<pub>")))
            res.add(sec, label, outcomes[0], outcomes[1])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- 3. change records


def check_records(real: Real, res: Results) -> None:
    lg = real.lineage
    sec = "3 records"
    pub = sorted(lg.PUBLIC_VALUE_FIELDS)[0]

    def accepted(side: str, rec: dict[str, Any]) -> bool:
        try:
            if side == "demo":
                demo_ledger.validate_change(rec)
            else:
                lg.Change(**rec)
            return True
        except Exception:  # noqa: BLE001
            return False

    h = "a" * 64
    cases: list[tuple[str, Callable[[str], dict[str, Any]]]] = [
        ("valid set_if_blank", lambda p: _record(1, "set_if_blank", p, 1, value="v")),
        ("valid replace_exact", lambda p: _record(1, "replace_exact", p, 1, from_value="a", to_value="b")),
        ("valid drop_column", lambda p: _record(1, "drop_column", "other", 1)),
        ("valid add_column", lambda p: _record(1, "add_column", "newcol", 1, label="L")),
        ("valid fill_from_file", lambda p: _record(1, "fill_from_file", "other", 1, source="s.csv", source_sha256=h)),
        ("valid replace_from_file", lambda p: _record(1, "replace_from_file", "other", 1, source="s.csv", source_sha256=h)),
        ("valid keep_documents", lambda p: _record(1, "keep_documents", "FileName", 1, value="DOC_00")),
        ("set_if_blank without value", lambda p: _record(1, "set_if_blank", p, 1)),
        ("set_if_blank with from_value", lambda p: _record(1, "set_if_blank", p, 1, value="v", from_value="a")),
        ("set_if_blank on a customer-data field", lambda p: _record(1, "set_if_blank", "vendorName", 1, value="v")),
        ("replace_exact on a customer-data field", lambda p: _record(1, "replace_exact", "vendorName", 1, from_value="a", to_value="b")),
        ("replace_exact without to_value", lambda p: _record(1, "replace_exact", p, 1, from_value="a")),
        ("replace_exact with value", lambda p: _record(1, "replace_exact", p, 1, from_value="a", to_value="b", value="v")),
        ("drop_column with value", lambda p: _record(1, "drop_column", "other", 1, value="v")),
        ("add_column without label", lambda p: _record(1, "add_column", "newcol", 1)),
        ("add_column with value", lambda p: _record(1, "add_column", "newcol", 1, label="L", value="v")),
        ("fill_from_file without source", lambda p: _record(1, "fill_from_file", "other", 1)),
        ("fill_from_file with a value", lambda p: _record(1, "fill_from_file", "other", 1, source="s.csv", source_sha256=h, value="v")),
        ("source given as a path", lambda p: _record(1, "replace_from_file", "other", 1, source="a/s.csv", source_sha256=h)),
        ("keep_documents on another field", lambda p: _record(1, "keep_documents", "other", 1, value="DOC")),
        ("keep_documents without value", lambda p: _record(1, "keep_documents", "FileName", 1)),
        ("lower-case ticket", lambda p: dict(_record(1, "drop_column", "other", 1), ticket="tkt-1")),
        ("change id of another ticket", lambda p: dict(_record(1, "drop_column", "other", 1), change_id="TKT-2-1")),
        ("empty reason", lambda p: dict(_record(1, "drop_column", "other", 1), reason="")),
        ("negative expected count", lambda p: _record(1, "drop_column", "other", -1)),
        ("unknown trigger", lambda p: dict(_record(1, "drop_column", "other", 1), trigger="whim")),
        ("unknown op", lambda p: _record(1, "rewrite", "other", 1)),
        ("confirmation kind owner_confirmed", lambda p: dict(_record(1, "drop_column", "other", 1),
                                                             confirmation={"kind": "owner_confirmed", "ref": "r"})),
        ("empty confirmation reference", lambda p: dict(_record(1, "drop_column", "other", 1),
                                                        confirmation={"kind": "bu", "ref": ""})),
        ("probe confirmation is accepted (freeze refuses it)", lambda p: dict(_record(1, "drop_column", "other", 1),
                                                                            confirmation={"kind": "pipeline_probe", "ref": "r"})),
    ]
    for label, make in cases:
        res.add(sec, label, accepted("demo", make("currency")), accepted("real", make(pub)))


# ---------------------------------------------------------------- 4. status rules


class Flow:
    """The same steps on a demo dataset and on a real dataset in a temporary folder."""

    def __init__(self, real: Real, tmp: Path, skip_public: bool = False):
        self.real, self.lg = real, real.lineage
        self.pub = sorted(self.lg.PUBLIC_VALUE_FIELDS)[0]
        self.skip_public = skip_public
        tmp.mkdir(parents=True, exist_ok=True)
        self.d_cases = tmp / "demo_cases"
        self.d_ds = tmp / "demo" / "parity_demo"
        self.r_root = tmp / "real_ws"
        self.r_ds = self.r_root / "datasets" / "fam" / "cty" / "parity_demo"
        self.r_cases = self.r_root / "projects"
        self.gates = tmp / "gates.json"
        self.gates.write_text(json.dumps({"skip_columns": ["currency"] if skip_public else []}), encoding="utf-8")
        docs = ["DOC_001", "DOC_002", "DOC_003", "DOC_004"]
        vals = ["A", "A", "", "B"]
        d_rows = [["File name", "Currency", "Other"], ["FileName", "currency", "other"]] + [[d, v, ""] for d, v in zip(docs, vals)]
        r_rows = [["File name", "Public", "Other"], ["FileName", self.pub, "other"]] + [[d, v, ""] for d, v in zip(docs, vals)]
        (self.d_ds / "versions" / "v1.0" / common.GT_REL).parent.mkdir(parents=True)
        (self.d_ds / "versions" / "v1.0" / common.GT_REL).write_bytes(render_gt(d_rows))
        root = self.r_ds / "versions" / "v1.0"
        (root / "ground_truth").mkdir(parents=True)
        (root / "ground_truth" / "ground_truth.csv").write_bytes(render_gt(r_rows))
        (root / "input").mkdir()
        for d in docs:
            (root / "input" / f"{d}.txt").write_text(f"synthetic {d}\n", encoding="utf-8")
        if skip_public:
            policies = self.r_root / "config" / "policies"
            policies.mkdir(parents=True)
            (policies / "p.json").write_text(json.dumps(
                {"evaluation": {"dataset_name": "parity_demo", "gt_skip_columns": [self.pub]}}), encoding="utf-8")
        self.steps: list[tuple[str, str, str]] = []

    # -- decisions
    def decide(self, by: str) -> None:
        d_path = self.d_cases / "TKT-1.json"
        d_case = json.loads(d_path.read_text(encoding="utf-8")) if d_path.is_file() else {"ticket": "TKT-1", "decisions": []}
        d_case["decisions"].append({"key": "k", "choice": "c", "decided_by": by})
        d_path.parent.mkdir(parents=True, exist_ok=True)
        d_path.write_text(json.dumps(d_case), encoding="utf-8")
        r_path = self.r_cases / "proj" / "cases" / "TKT-1" / "case.json"
        r_case = json.loads(r_path.read_text(encoding="utf-8")) if r_path.is_file() else {"decisions": []}
        r_case["decisions"].append({"key": "k", "decided_by": by, "date": "2000-01-01"})
        r_path.parent.mkdir(parents=True, exist_ok=True)
        r_path.write_text(json.dumps(r_case), encoding="utf-8")

    def record(self, name: str, demo: str, real: str) -> None:
        self.steps.append((name, demo, real))

    def _demo(self, *argv: str) -> str:
        return "ok" if quiet(demo_ledger.main, ["--cases-dir", str(self.d_cases), "--gates", str(self.gates), *argv]) == 0 else "refused"

    def _real(self, fn: Callable[[], Any]) -> str:
        try:
            fn()
            return "ok"
        except (self.lg.LineageError, ValueError):
            return "refused"

    def new(self, name: str, parent: str, version: str) -> None:
        d = self._demo("new", "--dataset-dir", str(self.d_ds), "--from", parent, "--to", version)
        r = self._real(lambda: self.lg.new_version(self.r_ds, parent, version))
        self.record(name, d, r)

    def add(self, name: str, version: str, op: str, expect: int, confirm: str = "owner_rule", field: str = "pub",
            **extra: Any) -> None:
        d_field = "currency" if field == "pub" else field
        r_field = self.pub if field == "pub" else field
        argv = ["add-change", "--dataset-dir", str(self.d_ds), "--version", version, "--ticket", "TKT-1",
                "--trigger", "gt_error", "--decision-key", "k", "--field", d_field, "--op", op,
                "--expect-changed", str(expect), "--confirmation-kind", confirm, "--confirmation-ref", "r", "--reason", "probe"]
        for key, flag in (("value", "--value"), ("from_value", "--from-value"), ("to_value", "--to-value")):
            if key in extra:
                argv += [flag, extra[key]]
        d = self._demo(*argv)
        n = len(json.loads((self.r_ds / "versions" / version / "lineage.json").read_text(encoding="utf-8"))["changes"]) + 1 \
            if (self.r_ds / "versions" / version / "lineage.json").is_file() else 1
        rec = _record(n, op, r_field, expect, **extra)
        rec["confirmation"] = {"kind": confirm, "ref": "r"}

        def real_add() -> None:
            self.lg.add_change(self.r_ds / "versions" / version, self.lg.Change(**rec), self.r_cases)

        self.record(name, d, self._real(real_add))

    def apply(self, name: str, version: str) -> None:
        d = self._demo("apply", "--dataset-dir", str(self.d_ds), "--version", version)
        r = self._real(lambda: self.lg.apply_version(self.r_ds / "versions" / version, self.r_cases))
        self.record(name, d, r)

    def freeze(self, name: str, version: str, approver: str = "tester") -> None:
        d = self._demo("freeze", "--dataset-dir", str(self.d_ds), "--version", version, "--approved-by", approver)
        r = self._real(lambda: self.lg.freeze_version(self.r_ds / "versions" / version, approver, self.r_cases))
        self.record(name, d, r)

    def verify(self, name: str, version: str) -> None:
        d = self._demo("verify", "--dataset-dir", str(self.d_ds), "--version", version)
        errors = self.lg.verify_version(self.r_ds / "versions" / version, self.r_cases)
        self.record(name, "ok" if d == "ok" else "fails", "ok" if not errors else "fails")

    def gt_paths(self, version: str) -> tuple[Path, Path]:
        return self.d_ds / "versions" / version / common.GT_REL, self.r_ds / "versions" / version / self.lg.GROUND_TRUTH_REL


def check_flows(real: Real, res: Results) -> None:
    sec = "4 status rules"
    tmp = Path(tempfile.mkdtemp(prefix="trust_parity_flow_"))
    try:
        # flow A: the full life of a version
        a = Flow(real, tmp / "a")
        a.new("new draft from the legacy root", "v1.0", "v1.1")
        a.new("a second child of the same parent", "v1.0", "v1.2")
        a.new("a bad version name", "v1.0", "version2")
        a.add("add-change without any decision", "v1.1", "replace_exact", 2, from_value="A", to_value="B")
        a.decide("agent")
        a.add("add-change with an agent-made decision", "v1.1", "replace_exact", 2, from_value="A", to_value="B")
        a.decide("user")
        a.add("add-change on a customer-data field", "v1.1", "replace_exact", 2, field="other", from_value="A", to_value="B")
        a.add("add-change with the decision of the user", "v1.1", "replace_exact", 2, from_value="A", to_value="B")
        a.add("add-change on the legacy root", "v1.0", "replace_exact", 2, from_value="A", to_value="B")
        a.freeze("freeze before apply", "v1.1")
        a.apply("apply", "v1.1")
        a.verify("verify the draft", "v1.1")
        a.freeze("freeze without an approver", "v1.1", approver=" ")
        a.freeze("freeze", "v1.1")
        a.add("add-change to a frozen version", "v1.1", "replace_exact", 2, from_value="A", to_value="B")
        a.apply("apply a frozen version", "v1.1")
        a.new("child of the frozen version", "v1.1", "v1.2")
        a.freeze("freeze a draft with no changes", "v1.2")
        a.new("child of a draft", "v1.2", "v1.3")
        d_gt, r_gt = a.gt_paths("v1.1")
        d_backup, r_backup = d_gt.read_bytes(), r_gt.read_bytes()
        d_gt.write_bytes(d_backup + b"x")
        r_gt.write_bytes(r_backup + b"x")
        a.verify("verify after a hand edit", "v1.1")
        d_gt.write_bytes(d_backup)
        r_gt.write_bytes(r_backup)
        a.verify("verify after the restore", "v1.1")
        d_gt.write_bytes(d_backup[len(common.BOM):])
        r_gt.write_bytes(r_backup[len(common.BOM):])
        a.verify("verify after the BOM was removed", "v1.1")
        d_gt.write_bytes(d_backup)
        r_gt.write_bytes(r_backup)
        d_lin = a.d_ds / "versions" / "v1.1" / "lineage.json"
        r_lin = a.r_ds / "versions" / "v1.1" / "lineage.json"
        d_text, r_text = d_lin.read_text(encoding="utf-8"), r_lin.read_text(encoding="utf-8")
        d_lin.write_text(d_text.replace('"reason": "probe"', '"reason": "edited"'), encoding="utf-8")
        r_lin.write_text(r_text.replace('"reason": "parity probe"', '"reason": "edited"').replace('"reason": "probe"', '"reason": "edited"'),
                         encoding="utf-8")
        a.verify("verify after the change list was edited", "v1.1")
        for name, demo, real_ in a.steps:
            res.add(sec, name, demo, real_)

        # flow B: a pipeline_probe can never freeze
        b = Flow(real, tmp / "b")
        b.decide("user")
        b.new("new draft", "v1.0", "v1.1")
        b.add("add a probe-confirmed change", "v1.1", "replace_exact", 2, confirm="pipeline_probe", from_value="A", to_value="B")
        b.apply("apply", "v1.1")
        b.freeze("freeze on a probe alone", "v1.1")
        for name, demo, real_ in b.steps:
            res.add(sec, "probe flow: " + name, demo, real_)

        # flow C: a field the policy skips scores nothing, so the ledger refuses a value change on it
        c = Flow(real, tmp / "c", skip_public=True)
        c.decide("user")
        c.new("new draft", "v1.0", "v1.1")
        c.add("replace_exact on a skipped field", "v1.1", "replace_exact", 2, from_value="A", to_value="B")
        c.add("drop_column on a skipped field", "v1.1", "drop_column", 4)
        for name, demo, real_ in c.steps:
            res.add(sec, "skip flow: " + name, demo, real_)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- 5. pin


def check_pin(real: Real, res: Results) -> None:
    sec = "5 pin check"
    chains: dict[str, tuple[list[tuple[str, str | None, str]], list[str]]] = {
        "linear chain": ([("v1.1", "v1.0", "frozen"), ("v1.2", "v1.1", "frozen"), ("v1.3", "v1.2", "draft")],
                         ["invoice_demo:v1.0", "invoice_demo:v1.1", "invoice_demo:v1.2", "invoice_demo:v1.3"]),
        "unrelated branch": ([("v1.1", "v1.0", "frozen"), ("v1.2", "v1.1", "frozen"), ("v1.5", "v1.1", "frozen")],
                             ["invoice_demo:v1.2", "invoice_demo:v1.1"]),
        "text sort of versions": ([("v1.9", "v1.8", "frozen"), ("v1.10", "v1.9", "frozen")], ["invoice_demo:v1.8"]),
        "only a draft successor": ([("v1.1", "v1.0", "draft")], ["invoice_demo:v1.0"]),
        "another dataset is ignored": ([("v1.1", "v1.0", "frozen")], ["other_demo:v1.0"]),
        "a pinned version that does not exist": ([("v1.1", "v1.0", "frozen")], ["invoice_demo:v9.9"]),
    }
    tmp = Path(tempfile.mkdtemp(prefix="trust_parity_pin_"))
    try:
        for label, (versions, pins) in chains.items():
            ws = tmp / label.replace(" ", "_")
            ledgers = []
            for version, parent, status in versions:
                path = ws / "ocr_eval_mlflow" / "datasets" / "fam" / "cty" / "invoice_demo" / "versions" / version / "lineage.json"
                path.parent.mkdir(parents=True)
                record = {"dataset": "invoice_demo", "version": version, "parent": parent, "status": status}
                path.write_text(json.dumps(record), encoding="utf-8")
                ledgers.append(record)
            for pin in pins:
                dataset, ver = demo_pin.parse_pin(pin)
                res.add(sec, f"{label}: newer than {pin}", demo_pin.newer_frozen_from(ledgers, dataset, ver),
                        real.pin.newer_frozen(dataset, ver, ws))
                for decisions, tag in (([], "no decision"), ([{"key": "dataset_version"}], "decision recorded"),
                                       ([{"key": "something_else"}], "other decision")):
                    res.add(sec, f"{label}: problem for {pin} with {tag}",
                            demo_pin.pin_problem(pin, decisions, ledgers) is None,
                            real.pin.pin_problem(pin, decisions, ws) is None)
        for bad in ("v1.1", ":v1.1", "invoice_demo:", ""):
            res.add(sec, f"malformed pin {bad!r}", demo_pin.pin_problem(bad, [], []) is None,
                    real.pin.pin_problem(bad, [], tmp) is None)
        res.add(sec, "no pin is never a problem", demo_pin.pin_problem(None, [], []), real.pin.pin_problem(None, [], tmp))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- 6. comparability


def check_comparability(real: Real, res: Results) -> None:
    sec = "6 comparability"
    base = {"form": "f", "dataset_release": "r1", "evaluation_hash": "e", "document_set_hash": "d",
            "field_policy_hash": "p", "execution_contract_hash": "x"}
    pairs = {
        "identical": (base, dict(base)),
        "dataset release differs": (base, dict(base, dataset_release="r2")),
        "form differs": (base, dict(base, form="g")),
        "contract differs": (base, dict(base, execution_contract_hash="y")),
        "evaluation differs": (base, dict(base, evaluation_hash="z")),
        "document set differs": (base, dict(base, document_set_hash="z")),
        "policy differs": (base, dict(base, field_policy_hash="z")),
        "contract missing on one side": (base, {k: v for k, v in base.items() if k != "execution_contract_hash"}),
        "contract None on one side": (base, dict(base, execution_contract_hash=None)),
        "contract empty string": (base, dict(base, execution_contract_hash="")),
        "missing AND different": (base, dict(base, dataset_release="r2", execution_contract_hash=None)),
        "both sides empty": ({}, {}),
        "form missing": (base, {k: v for k, v in base.items() if k != "form"}),
    }
    for label, (left, right) in pairs.items():
        d, r = demo_comp.compare_pair_context(left, right), real.comp.compare_pair_context(left, right)
        res.add(sec, f"pair: {label}", d.to_dict(), r.to_dict())
    for label, ctx in {"complete": base, "one missing": {k: v for k, v in base.items() if k != "form"}, "empty": {}}.items():
        d, r = demo_comp.compare_single_pair_context(ctx), real.comp.compare_single_pair_context(ctx)
        res.add(sec, f"single: {label}", d.to_dict(), r.to_dict())


# ---------------------------------------------------------------- 7. canonical comparison


def check_scorer(real: Real, res: Results) -> None:
    sec = "7 canonical compare"
    sc = real.scorer
    values = [
        ("invoiceTotal", "１２３.５０", "123.50", {}),
        ("invoiceTotal", "123.50", "123.5", {}),
        ("vendorName", "Northwind Supply", "northwind supply", {}),
        ("vendorName", "Northwind  Supply", "NorthwindSupply", {"canonical_name_fields": ["vendorName"]}),
        ("vendorName", "Northwind  Supply", "NorthwindSupply", {}),
        ("issued", "2026/1/5", "2026-01-05", {}),
        ("issued", "2026年1月5日", "2026-01-05", {}),
        ("issued", "2026-13-45", "2026-13-45", {}),
        ("memo", None, "", {}),
        ("memo", "", None, {}),
        ("memo", " PO-1 ", "PO-1", {}),
        ("kana", "ア・イ", "ア･イ", {"canonical_middledot_fields": ["kana"]}),
        ("kana", "ア・イ", "ア･イ", {}),
        ("memo", "n/a", "", {}),
    ]
    for field, predicted, truth, kw in values:
        d = common.compare_value(field, predicted, truth, **kw)
        r = sc.compare_value(field, predicted, truth, **kw)
        res.add(sec, f"compare {field}: {predicted!r} vs {truth!r} {sorted(kw)}",
                (d["match_type"], d["exact_match"], d["canonical_match"]),
                (r.match_type, r.exact_match, r.canonical_match))
        res.add(sec, f"canonicalize {field}: {predicted!r} {sorted(kw)}",
                common.canonicalize(predicted, field, **kw), sc.canonicalize(predicted, field, **kw))
    pred = {"a": "１", "b": "x", "c": None}
    truth = {"a": "1", "b": "X", "c": ""}
    res.add(sec, "evaluate_ground_truth counts", common.evaluate_ground_truth(pred, truth), sc.evaluate_ground_truth(pred, truth))


# ---------------------------------------------------------------- 8. variance


def check_variance(real: Real, res: Results) -> None:
    sec = "8 variance"
    models = real.variance_models

    def real_report(runs):
        rep = real.variance.analyze_multi_run_variance([models.VarianceInput(run_id=i, documents=d) for i, d in runs])
        return {
            "docs": {d.document_id: {f.field_name: (f.consistency_pct, f.confidence, f.agreement_count, f.unique_values,
                                                    f.majority_value) for f in d.fields} for d in rep.documents},
            "agg": [(a.field_name, a.avg_consistency_pct, a.always_same_pct, a.variance_score, a.total_documents,
                     a.high_count, a.medium_count, a.low_count) for a in rep.field_aggregates],
            "excluded": list(rep.excluded_documents)}

    def demo_report(runs):
        rep = demo_var.analyze(runs)
        return {
            "docs": {d: {f: (v["consistency_pct"], v["confidence"], v["agreement_count"], v["unique_values"],
                             v["majority_value"]) for f, v in fields.items()} for d, fields in rep["documents"].items()},
            "agg": [(a["field_name"], a["avg_consistency_pct"], a["always_same_pct"], a["variance_score"],
                     a["total_documents"], a["high_count"], a["medium_count"], a["low_count"]) for a in rep["field_aggregates"]],
            "excluded": rep["excluded_documents"]}

    def pair(label, runs):
        try:
            d = demo_report(runs)
        except Exception as exc:  # noqa: BLE001
            d = ("error", str(exc))
        try:
            r = real_report(runs)
        except Exception as exc:  # noqa: BLE001
            r = ("error", str(exc))
        res.add(sec, label, d, r)

    five = [(f"r{i}", {"d1": {"f": "a" if i else "b", "g": "same"}, "d2": {"f": "a", "g": "x"}}) for i in range(5)]
    pair("five repeats, one disagrees (MEDIUM)", five)
    pair("two repeats, tie (first value wins)", [("r1", {"d": {"f": "a"}}), ("r2", {"d": {"f": "b"}})])
    pair("four repeats, 2 vs 2 tie", [(f"r{i}", {"d": {"f": "ab"[i % 2]}}) for i in range(4)])
    pair("documents missing from one run are excluded", [("r1", {"d1": {"f": "a"}, "d2": {"f": "a"}}), ("r2", {"d1": {"f": "a"}})])
    pair("one run only", [("r1", {"d": {"f": "a"}})])
    pair("duplicate run ids", [("r", {"d": {"f": "a"}}), ("r", {"d": {"f": "a"}})])
    pair("no common documents", [("r1", {"d1": {"f": "a"}}), ("r2", {"d2": {"f": "a"}})])
    pair("a field missing in one run", [("r1", {"d": {"f": "a", "g": "1"}}), ("r2", {"d": {"f": "a"}})])
    tmp = Path(tempfile.mkdtemp(prefix="trust_parity_var_"))
    try:
        quiet(synth.main, ["data", "--root", str(tmp)])
        quiet(synth.main, ["runs", "--root", str(tmp), "--scenario", "aa_noise", "--repeats", "5"])
        for arm in ("baseline", "candidate"):
            pair(f"demo runs, {arm} arm, 5 repeats", demo_var.load_arm(tmp / "runs" / "aa_noise", arm))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- driver

KNOWN_DIFFERENCES = [
    ("public fields", "the demo allows values only for its own two fields; the real list is another, longer-lived one (differs by design)"),
    ("dates", "the real ledger stores created, frozen and decision dates; the demo stores none (byte-stable output)"),
    ("schema id", "the demo lineage uses its own schema id; the real file is validated by strict models"),
    ("files", "the real ledger copies input documents into every version and writes an MLflow manifest with input hashes; the demo has no inputs and a one-line manifest"),
    ("verify", "the demo verify also reports a non-linear chain (the real verify does not; the real `new` refuses a second child)"),
    ("verify", "the real verify checks the input files and manifest inputs; the demo cannot"),
    ("listing", "the real list sorts version folders as text and does not mark the newest; the demo sorts numerically and marks the newest frozen"),
    ("log", "the demo log prints the real line layout; the real log is not compared line by line"),
    ("decisions", "the real ledger reads decisions from the ticket case files of the project folders; the demo uses cases/<ticket>.json and an optional --decided-by"),
    ("confirmation", "owner_confirmed is not a ledger confirmation kind (it is a status of the expected value in the ticket tooling); section 3 shows both refuse it"),
    ("pin", "the real pin check runs inside the ticket tool (`case.py plan --dataset-version` warns, the validate rule reports it); the demo has a plain command and its own message wording; the real check looks only at the key of a recorded decision (who decided is a separate validate rule)"),
    ("comparator", "the deployed service comparator has a 'normalised' tier; the demo (like the experiment scorer) counts exact and canonical only"),
    ("metrics", "the real evaluation aggregates (presence, coverage, intervals) are not mirrored; the demo computes its own eight metrics"),
    ("gate", "worst-baseline gating, the baseline spread as tolerance, the BU pack rule and the p95 limit are demo choices; the real procedure is a recorded human review with the same evidence"),
]


def run_checks(real: Real) -> Results:
    res = Results()
    lineage_ok = real.lineage is not None
    if lineage_ok:
        for fn in (check_vocabulary, check_ops, check_records, check_flows):
            fn(real, res)
    else:
        res.skip("1 to 4 ledger", f"real lineage module not loaded ({real.skipped.get('lineage', 'unknown')})")
    for attr, section, fn in (("pin", "5 pin check", check_pin), ("comp", "6 comparability", check_comparability),
                              ("scorer", "7 canonical compare", check_scorer), ("variance", "8 variance", check_variance)):
        if getattr(real, attr) is None:
            res.skip(section, f"real module not loaded ({real.skipped.get(attr, 'unknown')})")
        else:
            fn(real, res)
    return res


def report(res: Results) -> int:
    print("PARITY of the demo with the REAL code (SIMULATION data only; real modules loaded read-only, no network)")
    sections = sorted({r[0] for r in res.rows})
    for section in sections:
        rows = [r for r in res.rows if r[0] == section]
        bad = [r for r in rows if not r[4]]
        print(f"  section {section}: {len(rows)} checks, {len(rows) - len(bad)} agree, {len(bad)} differ")
        for _s, name, demo, real, _ok in bad:
            print(f"    MISMATCH {name}\n      demo: {demo!r}\n      real: {real!r}")
    for section, why in res.skipped:
        print(f"  section {section}: SKIPPED ({why})")
    print("KNOWN DIFFERENCES (read from the code; not failures):")
    for area, text in KNOWN_DIFFERENCES:
        print(f"  - {area}: {text}")
    if res.mismatches:
        print(f"RESULT: MISMATCH ({len(res.mismatches)} of {len(res.rows)} checks differ)")
        return EXIT_FAIL
    if res.skipped:
        print(f"RESULT: no mismatch in {len(res.rows)} checks, but {len(res.skipped)} section(s) were skipped")
        return EXIT_UNDECIDED
    print(f"RESULT: all {len(res.rows)} checks agree")
    return EXIT_OK


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 all agree, 1 mismatch, 3 skipped.")
    parser.add_argument("--real-root", default=None, help="the workspace folder that holds ocr_eval_mlflow (default: found by walking up)")
    args = parser.parse_args(argv)
    root = find_real(args.real_root)
    if root is None:
        print("SKIPPED: the real repository (ocr_eval_mlflow) was not found; no parity claim is made.")
        return EXIT_UNDECIDED
    real = Real(root).load()
    try:
        return report(run_checks(real))
    finally:
        real.close()


if __name__ == "__main__":
    raise SystemExit(main())
