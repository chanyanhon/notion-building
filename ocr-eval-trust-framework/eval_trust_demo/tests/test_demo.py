"""Tests for the eval trust demo. Standard library only, fully deterministic. SIMULATION data only.

Run from the demo root:  python3 -B -m unittest discover -s tests
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

DEMO_ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(DEMO_ROOT / "tools"))

import abgate  # noqa: E402
import capture_expected  # noqa: E402
import check_parity  # noqa: E402
import common  # noqa: E402
import comparability  # noqa: E402
import ledger  # noqa: E402
import pin  # noqa: E402
import synth  # noqa: E402
import variance  # noqa: E402
from common import DemoError  # noqa: E402

TOOLS = DEMO_ROOT / "tools"


def run(module, *argv: str) -> tuple[int, str, str]:
    """Run a tool's main() in-process; return (exit code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = module.main(list(argv))
        except SystemExit as exc:  # argparse usage errors
            code = exc.code
    return code, out.getvalue(), err.getvalue()


class WorldCase(unittest.TestCase):
    """A fresh synthetic world in a temporary folder for every test."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="trust_demo_test_"))
        self.addCleanup(shutil.rmtree, self.root, ignore_errors=True)
        self.cases = self.root / "cases"
        self.ds = self.root / "datasets" / "invoice_demo"
        self.assertEqual(run(synth, "data", "--root", str(self.root))[0], 0)

    # helpers -------------------------------------------------------
    def L(self, *argv: str, gates: Path | None = None) -> tuple[int, str, str]:
        extra = ["--gates", str(gates)] if gates else []
        return run(ledger, "--cases-dir", str(self.cases), *extra, *argv)

    def decide(self, ticket="TKT-2", key="title_typo", by="user"):
        return self.L("decide", "--ticket", ticket, "--key", key, "--choice", "fix", "--decided-by", by)

    def add(self, version: str, op: str, field: str, expect: int, kind="owner_rule", ticket="TKT-2", key="title_typo",
            trigger="gt_error", gates=None, **opts: str):
        argv = ["add-change", "--dataset-dir", str(self.ds), "--version", version, "--ticket", ticket,
                "--trigger", trigger, "--decision-key", key, "--field", field, "--op", op,
                "--expect-changed", str(expect), "--confirmation-kind", kind, "--confirmation-ref", "ref",
                "--reason", "test"]
        for name, value in opts.items():
            argv += ["--" + name.replace("_", "-"), value]
        return self.L(*argv, gates=gates)

    def step(self, *argv: str) -> tuple[int, str, str]:
        result = self.L(*argv)
        self.assertEqual(result[0], 0, result)
        return result

    def new(self, parent: str, child: str):
        return self.L("new", "--dataset-dir", str(self.ds), "--from", parent, "--to", child)

    def apply(self, version: str):
        return self.L("apply", "--dataset-dir", str(self.ds), "--version", version)

    def freeze(self, version: str, by: str = "tester"):
        return self.L("freeze", "--dataset-dir", str(self.ds), "--version", version, "--approved-by", by)

    def verify(self, version: str | None = None):
        which = ["--version", version] if version else ["--all"]
        return self.L("verify", "--dataset-dir", str(self.ds), *which)

    def title_fix(self, version="v1.1", parent="v1.0"):
        """A frozen version that fixes the title typo on all 60 rows."""
        self.decide()
        self.assertEqual(self.new(parent, version)[0], 0)
        self.assertEqual(self.add(version, "replace_exact", "docTitle", 60, from_value="INVOCE", to_value="INVOICE")[0], 0)
        self.assertEqual(self.apply(version)[0], 0)
        self.assertEqual(self.freeze(version)[0], 0)

    def vpath(self, version: str, *parts: str) -> Path:
        return self.ds / "versions" / version / Path(*parts)

    def gt(self, version: str) -> Path:
        return self.vpath(version, common.GT_REL)

    def lineage(self, version: str) -> dict:
        return json.loads(self.vpath(version, "lineage.json").read_text(encoding="utf-8"))


# ======================================================================= common


class TestCommon(unittest.TestCase):
    def test_canonicalize_folds_full_width_and_strips(self):
        self.assertEqual(common.canonicalize(" １２３.５０ "), "123.50")

    def test_canonicalize_dates_are_symmetric(self):
        self.assertEqual(common.canonicalize("2026/1/5"), "2026-01-05")
        self.assertEqual(common.canonicalize("2026年1月5日"), common.canonicalize("2026-01-05"))

    def test_canonicalize_name_fields_collapse_spaces_only_for_listed_fields(self):
        self.assertEqual(common.canonicalize("A  B", "n", canonical_name_fields=["n"]), "AB")
        self.assertEqual(common.canonicalize("A  B", "n"), "A  B")

    def test_compare_value_tiers(self):
        self.assertEqual(common.compare_value("f", "x", "x")["match_type"], "exact")
        self.assertEqual(common.compare_value("f", "１", "1")["match_type"], "canonical")
        self.assertEqual(common.compare_value("f", "x", "y")["match_type"], "none")

    def test_canonical_match_counts_exact_and_canonical_but_not_case_differences(self):
        self.assertTrue(common.compare_value("f", "１", "1")["canonical_match"])
        self.assertFalse(common.compare_value("f", "abc", "ABC")["canonical_match"])

    def test_none_and_empty_are_canonically_equal_but_not_exact(self):
        result = common.compare_value("f", None, "")
        self.assertFalse(result["exact_match"])
        self.assertTrue(result["canonical_match"])

    def test_evaluate_ground_truth_counts(self):
        counts = common.evaluate_ground_truth({"a": "１", "b": "x"}, {"a": "1", "b": "y"})
        self.assertEqual(counts, {"fields_evaluated": 2, "exact_correct": 0, "canonical_correct": 1})

    def test_render_gt_always_has_a_bom_and_keeps_the_line_ending(self):
        rows = [["L"], ["FileName"], ["d"]]
        self.assertTrue(common.render_gt(rows).startswith(common.BOM))
        self.assertIn(b"\r\n", common.render_gt(rows, "\r\n"))
        self.assertNotIn(b"\r", common.render_gt(rows))

    def test_read_gt_text_detects_the_line_ending_and_needs_two_headers(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "gt.csv"
            path.write_bytes(common.render_gt([["L"], ["FileName"], ["d"]], "\r\n"))
            self.assertEqual(common.read_gt_text(path)[1], "\r\n")
            path.write_bytes(b"FileName\nd\n")
            with self.assertRaises(DemoError):
                common.read_gt_text(path)

    def test_digest_is_stable_and_order_independent(self):
        self.assertEqual(common.digest({"a": 1, "b": 2}), common.digest({"b": 2, "a": 1}))
        self.assertNotEqual(common.digest({"a": 1}), common.digest({"a": 2}))


# ======================================================================= synth


class TestSynth(WorldCase):
    def test_data_has_sixty_documents_and_the_title_typo_on_every_row(self):
        rows = common.read_gt(self.gt("v1.0"))
        self.assertEqual(len(rows) - 2, 60)
        title = rows[1].index("docTitle")
        self.assertEqual({r[title] for r in rows[2:]}, {"INVOCE"})

    def test_data_is_byte_identical_on_every_run(self):
        other = Path(tempfile.mkdtemp(prefix="trust_demo_test_"))
        self.addCleanup(shutil.rmtree, other, ignore_errors=True)
        run(synth, "data", "--root", str(other))
        a = (self.root / "datasets/invoice_demo/versions/v1.0" / common.GT_REL).read_bytes()
        b = (other / "datasets/invoice_demo/versions/v1.0" / common.GT_REL).read_bytes()
        self.assertEqual(a, b)

    def test_bu_snapshot_is_scoped_to_one_confirmed_cell_each(self):
        scope = common.load_json(self.root / "datasets/invoice_demo/bu_reported_cases/20261123" / common.SCOPE_REL)
        self.assertEqual(scope, {"BU_001": ["vendorName"], "BU_002": ["invoiceTotal"], "BU_003": ["docTitle"]})

    def test_source_files_have_fifty_values_and_five_corrections(self):
        run(synth, "source", "--root", str(self.root))
        full = common.read_gt(self.root / "local_sources/tax_ids.csv")
        self.assertEqual((len(full) - 2, sum(1 for r in full[2:] if r[1])), (60, 50))
        fixed = common.read_gt(self.root / "local_sources/tax_ids_corrected.csv")
        self.assertEqual(len(fixed) - 2, 5)

    def test_runs_are_deterministic_for_one_seed_and_differ_between_seeds(self):
        run(synth, "runs", "--root", str(self.root), "--scenario", "aa_noise", "--seed", "1")
        first = (self.root / "runs/aa_noise/baseline_r1/predictions.csv").read_bytes()
        run(synth, "runs", "--root", str(self.root), "--scenario", "aa_noise", "--seed", "1")
        self.assertEqual(first, (self.root / "runs/aa_noise/baseline_r1/predictions.csv").read_bytes())
        run(synth, "runs", "--root", str(self.root), "--scenario", "aa_noise", "--seed", "2")
        self.assertNotEqual(first, (self.root / "runs/aa_noise/baseline_r1/predictions.csv").read_bytes())

    def test_run_json_carries_the_contract_and_a_simulation_tag_but_no_timestamp(self):
        run(synth, "runs", "--root", str(self.root), "--scenario", "good_fix")
        meta = common.load_json(self.root / "runs/good_fix/candidate_r1/run.json")
        self.assertEqual(meta["execution_contract"]["concurrency"], 1)
        self.assertIn("SIMULATION", meta["simulation"])
        self.assertNotRegex(json.dumps(meta), r"\d{4}-\d{2}-\d{2}")

    def test_contract_drift_changes_only_the_candidate_contract(self):
        run(synth, "runs", "--root", str(self.root), "--scenario", "contract_drift")
        base = common.load_json(self.root / "runs/contract_drift/baseline_r1/run.json")["execution_contract"]
        cand = common.load_json(self.root / "runs/contract_drift/candidate_r1/run.json")["execution_contract"]
        self.assertEqual({k for k in base if base[k] != cand[k]}, {"image_dpi"})

    def test_no_contract_flag_writes_legacy_runs(self):
        run(synth, "runs", "--root", str(self.root), "--scenario", "good_fix", "--no-contract")
        self.assertNotIn("execution_contract", common.load_json(self.root / "runs/good_fix/baseline_r1/run.json"))

    def test_more_workers_mean_longer_latencies(self):
        run(synth, "runs", "--root", str(self.root), "--scenario", "aa_noise", "--concurrency", "1")
        one = sum(common.load_json(self.root / "runs/aa_noise/baseline_r1/run.json")["latencies_s"])
        run(synth, "runs", "--root", str(self.root), "--scenario", "aa_noise", "--concurrency", "3")
        three = sum(common.load_json(self.root / "runs/aa_noise/baseline_r1/run.json")["latencies_s"])
        self.assertAlmostEqual(three / one, 1.5, places=2)

    def test_runs_without_data_are_a_usage_error(self):
        empty = Path(tempfile.mkdtemp(prefix="trust_demo_test_"))
        self.addCleanup(shutil.rmtree, empty, ignore_errors=True)
        code, _, err = run(synth, "runs", "--root", str(empty), "--scenario", "good_fix")
        self.assertEqual(code, 2)
        self.assertIn("synth.py data", err)

    def test_scenarios_lists_five(self):
        out = run(synth, "scenarios")[1]
        for name in ("good_fix", "bu_only_trap", "aa_noise", "latency_regress", "contract_drift"):
            self.assertIn(name, out)


# ======================================================================= ledger


class TestLedgerRules(WorldCase):
    def test_legacy_root_is_listed_and_is_the_newest(self):
        code, out, _ = self.L("list", "--dataset-dir", str(self.ds))
        self.assertEqual(code, 0)
        self.assertIn("legacy", out)
        self.assertIn("<- newest frozen", out)

    def test_new_needs_an_existing_parent_and_a_good_version_name(self):
        self.assertEqual(self.new("v9.9", "v9.10")[0], 1)
        code, _, err = self.new("v1.0", "version2")
        self.assertEqual(code, 1)
        self.assertIn("must look like", err)

    def test_add_change_needs_a_user_decision(self):
        self.assertEqual(self.new("v1.0", "v1.1")[0], 0)
        code, _, err = self.add("v1.1", "replace_exact", "docTitle", 60, from_value="INVOCE", to_value="INVOICE")
        self.assertEqual(code, 1)
        self.assertIn("no user decision", err)

    def test_a_decision_made_by_the_agent_does_not_count(self):
        self.decide(by="agent")
        self.new("v1.0", "v1.1")
        code, _, err = self.add("v1.1", "replace_exact", "docTitle", 60, from_value="INVOCE", to_value="INVOICE")
        self.assertEqual(code, 1)
        self.assertIn("not decided by the user", err)

    def test_customer_data_fields_never_reach_the_ledger(self):
        self.decide()
        self.new("v1.0", "v1.1")
        code, _, err = self.add("v1.1", "set_if_blank", "vendorName", 1, value="X")
        self.assertEqual(code, 1)
        self.assertIn("not public", err)

    def test_the_chain_is_linear(self):
        self.new("v1.0", "v1.1")
        code, _, err = self.new("v1.0", "v1.2")
        self.assertEqual(code, 1)
        self.assertIn("chain is linear", err)

    def test_a_draft_cannot_be_a_parent(self):
        self.new("v1.0", "v1.1")
        code, _, err = self.new("v1.1", "v1.2")
        self.assertEqual(code, 1)
        self.assertIn("is a draft", err)

    def test_title_fix_apply_verify_freeze_and_list(self):
        self.title_fix()
        self.assertEqual(self.verify()[0], 0)
        self.assertIn("<- newest frozen", self.L("list", "--dataset-dir", str(self.ds))[1].split("v1.1")[1])
        self.assertEqual(self.lineage("v1.1")["status"], "frozen")

    def test_corrected_title_is_in_the_new_ground_truth(self):
        self.title_fix()
        rows = common.read_gt(self.gt("v1.1"))
        title = rows[1].index("docTitle")
        self.assertEqual({r[title] for r in rows[2:]}, {"INVOICE"})

    def test_a_frozen_version_is_never_edited(self):
        self.title_fix()
        code, _, err = self.add("v1.1", "set_if_blank", "docTitle", 1, value="INVOICE")
        self.assertEqual(code, 1)
        self.assertIn("create a child", err)

    def test_the_legacy_root_is_read_only(self):
        self.decide()
        code, _, err = self.add("v1.0", "set_if_blank", "docTitle", 1, value="X")
        self.assertEqual(code, 1)
        self.assertIn("legacy", err)

    def test_a_wrong_expected_count_stops_apply(self):
        self.decide()
        self.new("v1.0", "v1.1")
        self.add("v1.1", "replace_exact", "docTitle", 59, from_value="INVOCE", to_value="INVOICE")
        code, _, err = self.apply("v1.1")
        self.assertEqual(code, 1)
        self.assertIn("expected 59 changed cells, would change 60", err)
        self.assertFalse(self.gt("v1.1").exists())

    def test_a_probe_alone_cannot_freeze(self):
        self.decide()
        self.new("v1.0", "v1.1")
        self.add("v1.1", "replace_exact", "docTitle", 60, kind="pipeline_probe", from_value="INVOCE", to_value="INVOICE")
        self.apply("v1.1")
        code, _, err = self.freeze("v1.1")
        self.assertEqual(code, 1)
        self.assertIn("pipeline_probe", err)
        self.assertEqual(self.lineage("v1.1")["status"], "draft")

    def test_freeze_needs_changes_an_approver_and_an_applied_version(self):
        self.new("v1.0", "v1.1")
        self.assertIn("no change records", self.freeze("v1.1")[2])
        self.decide()
        self.add("v1.1", "replace_exact", "docTitle", 60, from_value="INVOCE", to_value="INVOICE")
        self.assertIn("ground truth missing", self.freeze("v1.1")[2])
        self.apply("v1.1")
        self.assertIn("approved_by is required", self.freeze("v1.1", by=" ")[2])

    def test_a_hand_edit_is_detected_and_a_restore_verifies(self):
        self.title_fix()
        path = self.gt("v1.1")
        original = path.read_bytes()
        path.write_bytes(original.replace(b"INVOICE", b"INVOICx", 1))
        code, _, err = self.verify()
        self.assertEqual(code, 1)
        self.assertIn("hand edit", err)
        path.write_bytes(original)
        self.assertEqual(self.verify()[0], 0)

    def test_a_missing_bom_is_detected(self):
        self.title_fix()
        path = self.gt("v1.1")
        path.write_bytes(path.read_bytes()[len(common.BOM):])
        self.assertIn("BOM", self.verify()[2])

    def test_an_edited_change_list_is_detected_after_freezing(self):
        self.title_fix()
        path = self.vpath("v1.1", "lineage.json")
        path.write_text(path.read_text(encoding="utf-8").replace('"reason": "test"', '"reason": "edited"'), encoding="utf-8")
        self.assertIn("change-list hash mismatch", self.verify()[2])

    def test_verify_requires_every_decision_to_exist(self):
        self.title_fix()
        (self.cases / "TKT-2.json").unlink()
        self.assertIn("decision 'title_typo' not found", self.verify()[2])

    def test_verify_needs_version_or_all(self):
        self.assertEqual(run(ledger, "verify", "--dataset-dir", str(self.ds))[0], 2)

    def test_a_second_child_made_by_hand_is_reported_as_not_linear(self):
        self.title_fix()
        shutil.copytree(self.vpath("v1.1"), self.vpath("v1.2"))
        path = self.vpath("v1.2", "lineage.json")
        path.write_text(path.read_text(encoding="utf-8").replace('"version": "v1.1"', '"version": "v1.2"'), encoding="utf-8")
        self.assertIn("not linear", self.verify("v1.2")[2])

    def test_log_shows_ticket_trigger_op_count_and_confirmation(self):
        self.title_fix()
        out = self.L("log", "--dataset-dir", str(self.ds))[1]
        self.assertIn("TKT-2-1 gt_error docTitle replace_exact n=60 confirmed=owner_rule(ref) decision=title_typo", out)

    def test_a_line_ending_of_the_parent_is_kept(self):
        rows = common.read_gt(self.gt("v1.0"))
        self.gt("v1.0").write_bytes(common.render_gt(rows, "\r\n"))
        self.title_fix()
        data = self.gt("v1.1").read_bytes()
        self.assertTrue(data.startswith(common.BOM))
        self.assertIn(b"\r\n", data)

    def test_stored_files_contain_no_dates(self):
        self.title_fix()
        for name in ("lineage.json", "manifest.json"):
            self.assertNotRegex((self.vpath("v1.1") / name).read_text(encoding="utf-8"), r"\d{4}-\d{2}-\d{2}")
        self.assertNotRegex((self.cases / "TKT-2.json").read_text(encoding="utf-8"), r"\d{4}-\d{2}-\d{2}")

    def test_the_same_inputs_give_the_same_hash_in_two_worlds(self):
        self.title_fix()
        first = self.lineage("v1.1")["frozen"]["gt_sha256"]
        other = Path(tempfile.mkdtemp(prefix="trust_demo_test_"))
        self.addCleanup(shutil.rmtree, other, ignore_errors=True)
        run(synth, "data", "--root", str(other))
        run(ledger, "--cases-dir", str(other / "cases"), "decide", "--ticket", "TKT-2", "--key", "title_typo", "--choice", "x")
        ds = other / "datasets" / "invoice_demo"
        run(ledger, "new", "--dataset-dir", str(ds), "--from", "v1.0", "--to", "v1.1")
        run(ledger, "--cases-dir", str(other / "cases"), "add-change", "--dataset-dir", str(ds), "--version", "v1.1",
            "--ticket", "TKT-2", "--trigger", "gt_error", "--decision-key", "title_typo", "--field", "docTitle",
            "--op", "replace_exact", "--from-value", "INVOCE", "--to-value", "INVOICE", "--expect-changed", "60",
            "--confirmation-kind", "owner_rule", "--confirmation-ref", "ref", "--reason", "test")
        run(ledger, "--cases-dir", str(other / "cases"), "apply", "--dataset-dir", str(ds), "--version", "v1.1")
        self.assertEqual(common.sha256_file(ds / "versions/v1.1" / common.GT_REL), first)


class TestLedgerOps(WorldCase):
    """The seven operations: set_if_blank, replace_exact, drop_column, add_column, fill_from_file, replace_from_file, keep_documents."""

    def setUp(self):
        super().setUp()
        run(synth, "source", "--root", str(self.root))
        self.src = self.root / "local_sources"
        self.decide()
        self.new("v1.0", "v1.1")

    def draft_gt(self, version="v1.1"):
        return common.read_gt(self.gt(version))

    def test_set_if_blank_fills_only_blank_cells(self):
        self.add("v1.1", "set_if_blank", "docTitle", 0, value="X")
        self.assertEqual(self.apply("v1.1")[0], 0)
        rows = self.draft_gt()
        self.assertEqual({r[rows[1].index("docTitle")] for r in rows[2:]}, {"INVOCE"})

    def test_replace_exact_changes_matching_cells(self):
        self.add("v1.1", "replace_exact", "currency", 0, from_value="GBP", to_value="USD")
        self.assertEqual(self.apply("v1.1")[0], 0)

    def test_drop_column_removes_both_headers_and_the_data(self):
        self.add("v1.1", "drop_column", "memo", 60)
        self.assertEqual(self.apply("v1.1")[0], 0)
        rows = self.draft_gt()
        self.assertNotIn("memo", rows[1])
        self.assertEqual({len(r) for r in rows}, {len(self.draft_gt("v1.0")[0]) - 1})

    def test_add_column_adds_a_blank_column(self):
        self.add("v1.1", "add_column", "taxId", 60, trigger="schema_change", label="Tax id")
        self.assertEqual(self.apply("v1.1")[0], 0)
        rows = self.draft_gt()
        self.assertEqual((rows[0][-1], rows[1][-1]), ("Tax id", "taxId"))
        self.assertEqual({r[-1] for r in rows[2:]}, {""})

    def test_add_column_twice_is_refused(self):
        self.add("v1.1", "add_column", "memo", 60, trigger="schema_change", label="Memo")
        code, _, err = self.apply("v1.1")
        self.assertEqual(code, 1)
        self.assertIn("already exists", err)

    def test_fill_from_file_fills_fifty_cells_and_records_name_and_hash_only(self):
        self.add("v1.1", "add_column", "taxId", 60, trigger="schema_change", label="Tax id")
        self.assertEqual(self.add("v1.1", "fill_from_file", "taxId", 50, source=str(self.src / "tax_ids.csv"))[0], 0)
        self.assertEqual(self.apply("v1.1")[0], 0)
        record = self.lineage("v1.1")["changes"][1]
        self.assertEqual((record["source"], record["source_sha256"]), ("tax_ids.csv", common.sha256_file(self.src / "tax_ids.csv")))
        self.assertNotIn("TX-", self.vpath("v1.1", "lineage.json").read_text(encoding="utf-8"))
        self.assertEqual(sum(1 for r in self.draft_gt()[2:] if r[-1]), 50)

    def test_fill_from_file_needs_a_source_that_exists(self):
        self.assertIn("needs --source", self.add("v1.1", "fill_from_file", "taxId", 1)[2])
        self.assertIn("source file not found", self.add("v1.1", "fill_from_file", "taxId", 1, source=str(self.src / "nope.csv"))[2])

    def test_a_changed_source_file_stops_apply(self):
        self.add("v1.1", "add_column", "taxId", 60, trigger="schema_change", label="Tax id")
        self.add("v1.1", "fill_from_file", "taxId", 50, source=str(self.src / "tax_ids.csv"))
        copied = self.vpath("v1.1", "ground_truth", "sources", "tax_ids.csv")
        copied.write_bytes(copied.read_bytes() + b"x")
        code, _, err = self.apply("v1.1")
        self.assertEqual(code, 1)
        self.assertIn("does not match the recorded sha256", err)

    def test_fill_from_file_with_a_wrong_count_stops_apply(self):
        self.add("v1.1", "add_column", "taxId", 60, trigger="schema_change", label="Tax id")
        self.add("v1.1", "fill_from_file", "taxId", 60, source=str(self.src / "tax_ids.csv"))
        self.assertIn("expected 60 filled cells, would change 50", self.apply("v1.1")[2])

    def test_replace_from_file_overwrites_five_cells(self):
        self.add("v1.1", "add_column", "taxId", 60, trigger="schema_change", label="Tax id")
        self.add("v1.1", "fill_from_file", "taxId", 50, source=str(self.src / "tax_ids.csv"))
        self.apply("v1.1")
        self.freeze("v1.1")
        self.new("v1.1", "v1.2")
        self.add("v1.2", "replace_from_file", "taxId", 5, source=str(self.src / "tax_ids_corrected.csv"))
        self.assertEqual(self.apply("v1.2")[0], 0)
        old, new = self.draft_gt("v1.1"), self.draft_gt("v1.2")
        self.assertEqual(sum(a != b for a, b in zip(old[2:], new[2:])), 5)

    def test_keep_documents_removes_the_other_rows(self):
        self.add("v1.1", "keep_documents", "FileName", 51, trigger="policy_change", value="DOC_00")
        self.assertEqual(self.apply("v1.1")[0], 0)
        self.assertEqual(len(self.draft_gt()) - 2, 9)

    def test_keep_documents_with_a_wrong_count_stops_apply(self):
        self.add("v1.1", "keep_documents", "FileName", 50, trigger="policy_change", value="DOC_00")
        self.assertIn("expected 50 removed documents, would remove 51", self.apply("v1.1")[2])

    def test_keep_documents_must_match_something(self):
        self.add("v1.1", "keep_documents", "FileName", 60, trigger="policy_change", value="NOPE")
        self.assertIn("no document matches", self.apply("v1.1")[2])

    def test_record_shape_rules_are_enforced_before_anything_is_stored(self):
        self.assertEqual(self.add("v1.1", "set_if_blank", "docTitle", 1)[0], 1)  # no value
        self.assertEqual(self.add("v1.1", "drop_column", "memo", 60, value="x")[0], 1)  # takes no value
        self.assertEqual(self.add("v1.1", "add_column", "taxId", 60)[0], 1)  # needs a label
        self.assertEqual(self.add("v1.1", "keep_documents", "memo", 1, value="x")[0], 1)  # needs FileName
        self.assertEqual(self.lineage("v1.1")["changes"], [])

    def test_a_confirmation_kind_outside_the_ledger_is_refused(self):
        code = self.add("v1.1", "drop_column", "memo", 60, kind="owner_confirmed")[0]
        self.assertEqual(code, 2)  # argparse: not one of the three kinds

    def test_policy_skip_columns_refuse_value_changes_but_allow_drop_column(self):
        gates = self.root / "gates_skip.json"
        gates.write_text(json.dumps({"skip_columns": ["docTitle"]}), encoding="utf-8")
        code, _, err = self.add("v1.1", "replace_exact", "docTitle", 60, from_value="INVOCE", to_value="INVOICE", gates=gates)
        self.assertEqual(code, 1)
        self.assertIn("skip_columns", err)
        self.assertEqual(self.add("v1.1", "drop_column", "docTitle", 60, gates=gates)[0], 0)

    def test_change_ids_count_per_ticket(self):
        self.add("v1.1", "drop_column", "memo", 60)
        self.add("v1.1", "add_column", "taxId", 60, trigger="schema_change", label="T")
        self.assertEqual([c["change_id"] for c in self.lineage("v1.1")["changes"]], ["TKT-2-1", "TKT-2-2"])


# ======================================================================= pin


class TestPin(WorldCase):
    def check(self, pinned: str, ticket: str | None = None):
        argv = ["--cases-dir", str(self.cases), "check", "--dataset-dir", str(self.ds), "--pin", pinned]
        return run(pin, *argv, *(["--ticket", ticket] if ticket else []))

    def test_the_newest_frozen_version_is_accepted(self):
        self.title_fix()
        self.assertEqual(self.check("invoice_demo:v1.1")[0], 0)

    def test_an_older_pin_with_a_newer_frozen_version_is_a_problem(self):
        self.title_fix()
        code, _, err = self.check("invoice_demo:v1.0")
        self.assertEqual(code, 1)
        self.assertIn("newer frozen version(s) exist: v1.1", err)

    def test_the_decision_with_the_key_dataset_version_accepts_the_older_pin(self):
        self.title_fix()
        self.decide(ticket="TKT-9", key="dataset_version")
        self.assertEqual(self.check("invoice_demo:v1.0", "TKT-9")[0], 0)

    def test_a_decision_with_another_key_is_not_enough(self):
        self.title_fix()
        self.decide(ticket="TKT-9", key="something_else")
        self.assertEqual(self.check("invoice_demo:v1.0", "TKT-9")[0], 1)

    def test_a_draft_successor_is_ignored(self):
        self.new("v1.0", "v1.1")
        self.assertEqual(self.check("invoice_demo:v1.0")[0], 0)

    def test_an_unrelated_branch_does_not_fire(self):
        ledgers = [{"dataset": "d", "version": "v1.1", "parent": "v1.0", "status": "frozen"},
                   {"dataset": "d", "version": "v1.2", "parent": "v1.1", "status": "frozen"},
                   {"dataset": "d", "version": "v1.5", "parent": "v1.1", "status": "frozen"}]
        self.assertEqual(pin.newer_frozen_from(ledgers, "d", "v1.2"), [])
        self.assertEqual(pin.newer_frozen_from(ledgers, "d", "v1.1"), ["v1.2", "v1.5"])

    def test_versions_are_sorted_as_text_like_the_real_code(self):
        ledgers = [{"dataset": "d", "version": "v1.9", "parent": "v1.8", "status": "frozen"},
                   {"dataset": "d", "version": "v1.10", "parent": "v1.9", "status": "frozen"}]
        self.assertEqual(pin.newer_frozen_from(ledgers, "d", "v1.8"), ["v1.10", "v1.9"])

    def test_a_pin_must_look_like_dataset_colon_version(self):
        for bad in ("v1.1", ":v1.1", "invoice_demo:"):
            self.assertIn("must look like", pin.pin_problem(bad, [], []))
        self.assertIsNone(pin.pin_problem("", [], []))
        self.assertIsNone(pin.pin_problem(None, [], []))

    def test_another_dataset_name_never_matches(self):
        self.title_fix()
        self.assertEqual(self.check("other_demo:v1.0")[0], 0)


# ======================================================================= comparability


class TestComparability(unittest.TestCase):
    BASE = {"form": "f", "dataset_release": "r", "evaluation_hash": "e", "document_set_hash": "d",
            "field_policy_hash": "p", "execution_contract_hash": "x"}

    def test_identical_contexts_pass(self):
        self.assertEqual(comparability.compare_pair_context(self.BASE, dict(self.BASE)).status, "PASS")

    def test_a_different_item_is_not_comparable(self):
        result = comparability.compare_pair_context(self.BASE, dict(self.BASE, execution_contract_hash="y"))
        self.assertEqual(result.status, "NOT_COMPARABLE")
        self.assertEqual(result.mismatches, ("execution_contract_hash mismatch",))

    def test_a_missing_item_is_unavailable_never_comparable(self):
        other = {k: v for k, v in self.BASE.items() if k != "execution_contract_hash"}
        self.assertEqual(comparability.compare_pair_context(self.BASE, other).status, "UNAVAILABLE")

    def test_an_empty_string_counts_as_missing(self):
        self.assertEqual(comparability.compare_pair_context(self.BASE, dict(self.BASE, form="")).status, "UNAVAILABLE")

    def test_missing_wins_over_a_mismatch(self):
        other = dict(self.BASE, dataset_release="other", execution_contract_hash=None)
        self.assertEqual(comparability.compare_pair_context(self.BASE, other).status, "UNAVAILABLE")

    def test_identity_scope_needs_form_and_release(self):
        result = comparability.compare_pair_context(self.BASE, dict(self.BASE, dataset_release="other"))
        self.assertEqual(result.checks["identity_scope"], "FAIL")

    def test_single_context_check_lists_what_is_missing(self):
        result = comparability.compare_single_pair_context({"form": "f"})
        self.assertEqual(result.status, "UNAVAILABLE")
        self.assertEqual(len(result.mismatches), 5)

    def test_compare_arms_ranks_unavailable_above_not_comparable(self):
        contexts = [self.BASE, dict(self.BASE, form="g"), {k: v for k, v in self.BASE.items() if k != "evaluation_hash"}]
        status, problems = comparability.compare_arms(contexts)
        self.assertEqual(status, "UNAVAILABLE")
        self.assertIn("form mismatch", problems)


# ======================================================================= variance


class TestVariance(unittest.TestCase):
    def test_identical_repeats_are_high(self):
        report = variance.analyze([("a", {"d": {"f": "x"}}), ("b", {"d": {"f": "x"}})])
        self.assertEqual(report["documents"]["d"]["f"]["confidence"], "HIGH")

    def test_one_disagreement_in_three_repeats_is_low(self):
        runs = [(r, {"d": {"f": v}}) for r, v in (("a", "x"), ("b", "x"), ("c", "y"))]
        field = variance.analyze(runs)["documents"]["d"]["f"]
        self.assertEqual((field["consistency_pct"], field["confidence"]), (66.67, "LOW"))

    def test_one_disagreement_in_five_repeats_is_medium(self):
        runs = [(f"r{i}", {"d": {"f": "y" if i == 0 else "x"}}) for i in range(5)]
        field = variance.analyze(runs)["documents"]["d"]["f"]
        self.assertEqual((field["consistency_pct"], field["confidence"]), (80.0, "MEDIUM"))

    def test_a_tie_takes_the_value_seen_first(self):
        field = variance.analyze([("a", {"d": {"f": "x"}}), ("b", {"d": {"f": "y"}})])["documents"]["d"]["f"]
        self.assertEqual(field["majority_value"], "x")

    def test_documents_missing_from_a_run_are_excluded(self):
        report = variance.analyze([("a", {"d1": {"f": "x"}, "d2": {"f": "x"}}), ("b", {"d1": {"f": "x"}})])
        self.assertEqual((list(report["documents"]), report["excluded_documents"]), (["d1"], ["d2"]))

    def test_aggregate_counts_and_score(self):
        runs = [(f"r{i}", {"d1": {"f": "x"}, "d2": {"f": "y" if i == 0 else "x"}}) for i in range(5)]
        agg = variance.analyze(runs)["field_aggregates"][0]
        self.assertEqual((agg["high_count"], agg["medium_count"], agg["always_same_pct"], agg["variance_score"]), (1, 1, 50.0, 10.0))

    def test_at_least_two_runs_with_unique_ids_and_common_documents(self):
        for runs in ([("a", {"d": {"f": "x"}})], [("a", {"d": {}}), ("a", {"d": {}})],
                     [("a", {"d1": {"f": "x"}}), ("b", {"d2": {"f": "x"}})]):
            with self.assertRaises(DemoError):
                variance.analyze(runs)

    def test_the_cli_reads_one_arm_of_a_runs_folder(self):
        root = Path(tempfile.mkdtemp(prefix="trust_demo_test_"))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        run(synth, "data", "--root", str(root))
        run(synth, "runs", "--root", str(root), "--scenario", "aa_noise")
        code, out, _ = run(variance, "--runs", str(root / "runs/aa_noise"), "--arm", "baseline")
        self.assertEqual(code, 0)
        self.assertIn("value stability across 3 baseline repeats", out)
        self.assertIn("MEDIUM cannot occur", out)

    def test_the_cli_needs_two_repeats(self):
        root = Path(tempfile.mkdtemp(prefix="trust_demo_test_"))
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        run(synth, "data", "--root", str(root))
        run(synth, "runs", "--root", str(root), "--scenario", "aa_noise", "--repeats", "1")
        self.assertEqual(run(variance, "--runs", str(root / "runs/aa_noise"))[0], 1)


# ======================================================================= score and gate


class GateWorld(unittest.TestCase):
    """One scored world shared by the read-only gate tests (v1.1 plus a BU snapshot, every scenario scored)."""

    @classmethod
    def setUpClass(cls):
        cls.root = Path(tempfile.mkdtemp(prefix="trust_demo_gate_"))
        cls.ds = cls.root / "datasets" / "invoice_demo"
        run(synth, "data", "--root", str(cls.root))
        cases = cls.root / "cases"
        run(ledger, "--cases-dir", str(cases), "decide", "--ticket", "TKT-2", "--key", "title_typo", "--choice", "x")
        run(ledger, "new", "--dataset-dir", str(cls.ds), "--from", "v1.0", "--to", "v1.1")
        run(ledger, "--cases-dir", str(cases), "add-change", "--dataset-dir", str(cls.ds), "--version", "v1.1",
            "--ticket", "TKT-2", "--trigger", "gt_error", "--decision-key", "title_typo", "--field", "docTitle",
            "--op", "replace_exact", "--from-value", "INVOCE", "--to-value", "INVOICE", "--expect-changed", "60",
            "--confirmation-kind", "owner_rule", "--confirmation-ref", "ref", "--reason", "test")
        run(ledger, "--cases-dir", str(cases), "apply", "--dataset-dir", str(cls.ds), "--version", "v1.1")
        for scenario in synth.SCENARIOS:
            cls.make(scenario)

    @classmethod
    def make(cls, scenario: str, *extra: str) -> Path:
        run(synth, "runs", "--root", str(cls.root), "--scenario", scenario, *extra)
        runs = cls.root / "runs" / scenario
        run(abgate, "score", "--runs", str(runs), "--gt", str(cls.ds / "versions/v1.1"),
            "--bu-gt", str(cls.ds / "bu_reported_cases/20261123"))
        return runs

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.root, ignore_errors=True)

    def gate(self, scenario: str, *extra: str):
        return run(abgate, "gate", "--runs", str(self.root / "runs" / scenario), "--target", "vendorName", *extra)

    def copy_runs(self, scenario: str) -> Path:
        tmp = Path(tempfile.mkdtemp(prefix="trust_demo_gate_copy_"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        shutil.copytree(self.root / "runs" / scenario, tmp / scenario)
        return tmp / scenario


class TestScoring(GateWorld):
    def test_score_stores_the_ground_truth_hash_and_context(self):
        score = common.load_json(self.root / "runs/good_fix/baseline_r1/score.json")
        self.assertEqual(score["gt_sha256"], common.sha256_file(self.ds / "versions/v1.1" / common.GT_REL))
        self.assertEqual(set(score["context"]), set(comparability.CONTEXT_KEYS))
        self.assertTrue(score["context"]["dataset_release"].startswith("invoice_demo:v1.1@"))

    def test_score_json_has_a_simulation_tag_and_no_timestamp(self):
        text = (self.root / "runs/good_fix/baseline_r1/score.json").read_text(encoding="utf-8")
        self.assertIn("SIMULATION", text)
        self.assertNotRegex(text, r"\d{4}-\d{2}-\d{2}")

    def test_the_main_ground_truth_has_three_hundred_cells_and_the_bu_pack_three(self):
        score = common.load_json(self.root / "runs/good_fix/baseline_r1/score.json")
        self.assertEqual((score["metrics"]["cells"], score["bu_metrics"]["cells"]), (300, 3))

    def test_the_wrong_ground_truth_moves_the_score_by_itself(self):
        runs = self.copy_runs("aa_noise")
        gt = lambda v: str(self.ds / "versions" / v)  # noqa: E731
        run(abgate, "score", "--runs", str(runs), "--gt", gt("v1.0"), "--run", "baseline_r1")
        old = common.load_json(runs / "baseline_r1/score.json")["metrics"]["accuracy"]
        run(abgate, "score", "--runs", str(runs), "--gt", gt("v1.1"), "--run", "baseline_r1")
        new = common.load_json(runs / "baseline_r1/score.json")["metrics"]["accuracy"]
        self.assertGreater(new - old, 0.1)

    def test_correctness_is_the_canonical_comparison(self):
        cells = abgate.score_cells({("d", "f"): "1", ("d", "g"): "x"}, {("d", "f"): ("１", "HIGH"), ("d", "g"): ("X", "HIGH")})
        self.assertEqual([c["correct"] for c in cells], [True, False])
        self.assertEqual([c["exact"] for c in cells], [False, False])

    def test_skip_columns_remove_cells_from_scoring(self):
        gates = self.root / "gates_skip.json"
        gates.write_text(json.dumps({"skip_columns": ["memo"]}), encoding="utf-8")
        runs = self.copy_runs("good_fix")
        run(abgate, "score", "--runs", str(runs), "--gt", str(self.ds / "versions/v1.1"), "--gates", str(gates))
        self.assertEqual(common.load_json(runs / "baseline_r1/score.json")["metrics"]["cells"], 240)

    def test_blank_truth_with_a_prediction_is_a_false_positive(self):
        cells = abgate.score_cells({("d", "f"): ""}, {("d", "f"): ("n/a", "HIGH")})
        metrics = abgate.metrics(cells, "f")
        self.assertEqual((metrics["blank_false_positive"], metrics["escaped_high_wrong"]), (1.0, 1.0))

    def test_metrics_never_divide_by_zero(self):
        self.assertEqual(abgate.metrics([], "f")["accuracy"], 0.0)

    def test_score_with_no_selected_run_is_a_usage_error(self):
        code, _, err = run(abgate, "score", "--runs", str(self.root / "runs/good_fix"), "--gt", str(self.ds / "versions/v1.1"),
                           "--run", "nope")
        self.assertEqual(code, 2)
        self.assertIn("no runs selected", err)


class TestGate(GateWorld):
    def test_a_good_fix_passes_and_shows_the_bu_case_better(self):
        code, out, _ = self.gate("good_fix")
        self.assertEqual(code, 0)
        self.assertIn("BU case better BU_001|vendorName", out)
        self.assertIn("VERDICT: PASS", out)

    def test_the_trap_fails_and_names_documents_and_the_bu_case(self):
        code, out, _ = self.gate("bu_only_trap")
        self.assertEqual(code, 1)
        self.assertIn("WORSE  DOC_", out)
        self.assertIn("BU CASE WORSE  BU_002|invoiceTotal", out)
        self.assertIn("no_target_doc_consistently_worse", out.split("VERDICT")[1])

    def test_the_a_a_control_passes_with_noise_tolerance(self):
        self.assertEqual(self.gate("aa_noise")[0], 0)

    def test_the_a_a_control_reports_the_noise_floor(self):
        out = self.gate("aa_noise")[1]
        self.assertRegex(out, r"two repeats of the SAME baseline differ on up to \d+ of 300 cells")

    def test_a_latency_regression_fails_on_p95(self):
        code, out, _ = self.gate("latency_regress")
        self.assertEqual(code, 1)
        self.assertIn("p95_latency_le_+25pct", out.split("VERDICT")[1])

    def test_strict_mode_removes_the_noise_tolerance(self):
        out = self.gate("good_fix", "--strict")[1]
        self.assertIn("OFF (strict)", out)

    def test_the_verdict_says_it_is_not_an_approval(self):
        self.assertIn("not an approval", self.gate("good_fix")[1])

    def test_json_output_has_the_verdict_and_the_gates(self):
        target = self.root / "out.json"
        self.gate("good_fix", "--json", str(target))
        data = common.load_json(target)
        self.assertEqual((data["verdict"], len(data["gates"])), ("PASS", 11))
        self.assertIn("SIMULATION", data["simulation"])

    def test_every_output_starts_with_the_simulation_banner(self):
        for out in (self.gate("good_fix")[1], run(variance, "--runs", str(self.root / "runs/aa_noise"))[1],
                    run(synth, "scenarios")[1]):
            self.assertTrue(out.startswith("SIMULATION:"), out[:60])

    def test_a_different_execution_contract_is_not_comparable_exit_two(self):
        code, _, err = self.gate("contract_drift")
        self.assertEqual(code, 2)
        self.assertIn("NOT COMPARABLE: execution_contract_hash mismatch", err)

    def test_runs_without_an_execution_contract_are_unavailable_exit_three(self):
        runs = self.make("good_fix", "--no-contract")
        self.addCleanup(self.make, "good_fix")
        code, _, err = run(abgate, "gate", "--runs", str(runs), "--target", "vendorName")
        self.assertEqual(code, 3)
        self.assertIn("UNAVAILABLE: execution_contract_hash unavailable", err)

    def test_scores_from_before_the_context_existed_are_unavailable(self):
        runs = self.copy_runs("good_fix")
        for path in runs.glob("*/score.json"):
            data = common.load_json(path)
            del data["context"]
            common.save_json(path, data)
        self.assertEqual(run(abgate, "gate", "--runs", str(runs), "--target", "vendorName")[0], 3)

    def test_mixed_ground_truth_is_refused_with_the_reason(self):
        runs = self.copy_runs("good_fix")
        run(abgate, "score", "--runs", str(runs), "--gt", str(self.ds / "versions/v1.0"),
            "--run", "baseline_r1", "--run", "baseline_r2", "--run", "baseline_r3")
        code, _, err = run(abgate, "gate", "--runs", str(runs), "--target", "vendorName")
        self.assertEqual(code, 2)
        self.assertIn("never compared across versions", err)

    def test_more_than_one_worker_makes_latency_load_evidence(self):
        runs = self.make("good_fix", "--concurrency", "3")
        self.addCleanup(self.make, "good_fix")
        code, out, _ = run(abgate, "gate", "--runs", str(runs), "--target", "vendorName")
        self.assertEqual(code, 0)
        self.assertIn("LOAD (not applied)", out)
        self.assertIn("load evidence", out)

    def test_load_evidence_never_hides_a_quality_failure(self):
        runs = self.make("bu_only_trap", "--concurrency", "3")
        self.addCleanup(self.make, "bu_only_trap")
        self.assertEqual(run(abgate, "gate", "--runs", str(runs), "--target", "vendorName")[0], 1)

    def test_gate_without_scores_is_a_usage_error(self):
        runs = self.copy_runs("good_fix")
        for path in runs.glob("*/score.json"):
            path.unlink()
        code, _, err = run(abgate, "gate", "--runs", str(runs), "--target", "vendorName")
        self.assertEqual(code, 2)
        self.assertIn("run `score` first", err)

    def test_fewer_than_three_repeats_warns(self):
        runs = self.root / "runs" / "aa_noise"
        shutil.rmtree(runs, ignore_errors=True)
        run(synth, "runs", "--root", str(self.root), "--scenario", "aa_noise", "--repeats", "2")
        self.addCleanup(self.make, "aa_noise")
        run(abgate, "score", "--runs", str(runs), "--gt", str(self.ds / "versions/v1.1"))
        self.assertIn("WARNING: fewer than 3 repeats", run(abgate, "gate", "--runs", str(runs), "--target", "vendorName")[1])

    def test_majority_flips_and_consistent_regressions(self):
        base = [{"a": True, "b": True, "c": False}] * 3
        cand = [{"a": False, "b": True, "c": True}, {"a": False, "b": True, "c": True}, {"a": True, "b": True, "c": False}]
        self.assertEqual(abgate.majority_flips(base, cand), (["a"], ["c"]))
        self.assertEqual(abgate.consistent_regressions(base, [{"a": False, "b": True, "c": False}] * 3), ["a"])

    def test_p95_takes_the_nearest_rank(self):
        self.assertEqual(abgate.p95([float(i) for i in range(1, 21)]), 19.0)
        self.assertEqual(abgate.p95([5.0]), 5.0)


# ======================================================================= parity, capture, hygiene


class TestParity(unittest.TestCase):
    def test_parity_with_the_real_code_agrees_or_is_skipped(self):
        if check_parity.find_real(None) is None:
            self.skipTest("the real repository is not next to the demo")
        try:
            import pydantic  # noqa: F401
        except ImportError:
            self.skipTest("pydantic is not installed")
        result = subprocess.run([sys.executable, "-B", str(TOOLS / "check_parity.py")], capture_output=True, text=True,
                                cwd=DEMO_ROOT, check=False)
        self.assertEqual(result.returncode, 0, result.stdout[-2500:] + result.stderr[-500:])
        self.assertIn("RESULT: all", result.stdout)
        self.assertIn("KNOWN DIFFERENCES", result.stdout)

    def test_parity_without_the_real_repository_is_skipped_exit_three(self):
        result = subprocess.run([sys.executable, "-B", str(TOOLS / "check_parity.py"), "--real-root", "/nonexistent-root"],
                                capture_output=True, text=True, cwd=DEMO_ROOT, check=False)
        # an explicit root that does not exist falls back to walking up; either it is found or the tool says SKIPPED
        self.assertIn(result.returncode, (0, 3))

    def test_parity_check_catches_a_changed_rule(self):
        if check_parity.find_real(None) is None:
            self.skipTest("the real repository is not next to the demo")
        original = ledger.FREEZABLE
        ledger.FREEZABLE = frozenset({"bu", "owner_rule", "pipeline_probe"})
        try:
            real = check_parity.Real(check_parity.find_real(None)).load()
            try:
                if real.lineage is None:
                    self.skipTest("pydantic is not installed")
                res = check_parity.Results()
                check_parity.check_vocabulary(real, res)
            finally:
                real.close()
        finally:
            ledger.FREEZABLE = original
        self.assertEqual([r[1] for r in res.mismatches], ["kinds that can freeze"])

    def test_known_differences_are_listed(self):
        self.assertGreaterEqual(len(check_parity.KNOWN_DIFFERENCES), 10)


class TestCapture(unittest.TestCase):
    def test_expected_output_is_up_to_date(self):
        self.assertEqual(capture_expected.main(["--check"]), 0)

    def test_expected_output_has_no_absolute_paths_dates_or_tmp_names(self):
        text = (DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        self.assertNotRegex(text, r"/Users/|/var/folders|/tmp/|trust_demo_capture")
        self.assertNotRegex(text, r"\b20\d\d-\d\d-\d\d\b")

    def test_every_moment_runs_a_tool_that_exists_and_prints_simulation(self):
        text = (DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8")
        self.assertIn("SIMULATION", text)
        for _heading, _notice, args in capture_expected.MOMENTS:
            if args[0].startswith("@"):
                continue
            self.assertTrue((TOOLS / args[0]).is_file(), args[0])


class TestHygiene(unittest.TestCase):
    FILES = [p for p in DEMO_ROOT.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix in
             {".py", ".md", ".json", ".txt", ""} and "work" not in p.relative_to(DEMO_ROOT).parts]

    def test_no_ticket_like_strings_remain(self):
        pattern = re.compile(r"jac-?[0-9]|vap-?[0-9]|jcl-?[0-9]|DEMO-[0-9]", re.I)
        found = [str(p.relative_to(DEMO_ROOT)) for p in self.FILES if pattern.search(p.read_text(encoding="utf-8", errors="ignore"))]
        self.assertEqual(found, [])

    def test_tools_use_no_clock(self):
        pattern = re.compile(r"date\.today|datetime\.now|time\.time\(|datetime\.utcnow|uuid4")
        found = [p.name for p in (DEMO_ROOT / "tools").glob("*.py") if pattern.search(p.read_text(encoding="utf-8"))
                 and p.name not in {"check_parity.py"}]
        self.assertEqual(found, [])

    def test_gitignore_covers_generated_folders_and_local_sources(self):
        text = (DEMO_ROOT / ".gitignore").read_text(encoding="utf-8")
        for entry in ("datasets/", "runs/", "cases/", ".synth/", "local_sources/", "__pycache__/"):
            self.assertIn(entry, text)

    def test_readme_states_the_real_number_of_tests(self):
        suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
        count = suite.countTestCases()
        readme = (DEMO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"{count} tests", readme)

    def test_the_old_smoke_script_is_gone(self):
        self.assertFalse((DEMO_ROOT / "tests" / "smoke_test.sh").exists())


if __name__ == "__main__":
    unittest.main()
