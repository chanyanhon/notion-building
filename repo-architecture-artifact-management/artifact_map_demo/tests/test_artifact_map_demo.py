"""Tests for the artifact map demo tools (standard library unittest only).

Run from the artifact_map_demo folder:

    python3 -m unittest discover -s tests -v

Most tests copy demo_workspace into a temporary folder first, so the real demo
workspace is never modified. Age checks use a fixed date (TODAY).
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

DEMO_ROOT = Path(__file__).resolve().parent.parent
TOOLS = DEMO_ROOT / "tools"
sys.path.insert(0, str(TOOLS))

import check_docs  # noqa: E402
import check_mirror  # noqa: E402
import check_privacy  # noqa: E402
import check_project_copies  # noqa: E402
import check_workspace_map  # noqa: E402
import plant  # noqa: E402
from common import (DEFAULT_WORKSPACE, IGNORE_FILE, MAP_FILE, IgnoreRules,  # noqa: E402
                    iter_files, load_json, sha256_file, write_json)

TODAY = date(2026, 11, 26)
TODAY_ARG = "2026-11-26"

CHECKS = {
    "mirror": lambda ws: check_mirror.check(ws),
    "project-copies": lambda ws: check_project_copies.check(ws),
    "workspace-map": lambda ws: check_workspace_map.check(ws, TODAY),
    "privacy": lambda ws: check_privacy.check(ws)[0],
    "docs": lambda ws: check_docs.check(ws, TODAY),
}

# Which checks must fail for each planted fault (and only those).
EXPECTED_FAILURES = {
    "drift": {"mirror"},
    "copy-drift": {"project-copies"},
    "leak": {"privacy"},
    "leak-value": {"privacy"},
    "stale-doc": {"docs"},
    "dead-ref": {"docs"},
    "unregistered-folder": {"workspace-map"},
    "missing-owner": {"workspace-map"},
    "stale-map-date": {"workspace-map"},
    "ignored-but-tracked": {"workspace-map", "privacy"},
}


def cli(script: str, *args: str) -> subprocess.CompletedProcess:
    """Run python3 tools/<script> from the demo root, as a user would."""
    return subprocess.run([sys.executable, str(TOOLS / script), *args],
                          capture_output=True, text=True, cwd=DEMO_ROOT, check=False)


def tree_hashes(root: Path) -> dict[str, str]:
    return {rel: sha256_file(root / rel) for rel in iter_files(root)}


class WorkspaceTestCase(unittest.TestCase):
    """Gives each test a private, writable copy of the demo workspace."""

    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.ws = self.tmp / "ws"
        shutil.copytree(DEFAULT_WORKSPACE, self.ws, ignore=shutil.ignore_patterns("__pycache__"))

    def planted(self, fault: str) -> Path:
        return plant.plant(fault, DEFAULT_WORKSPACE, self.tmp / f"planted_{fault}")


class CleanWorkspaceTests(unittest.TestCase):
    def test_every_check_passes_on_the_demo_workspace(self):
        for name, run in CHECKS.items():
            with self.subTest(check=name):
                self.assertEqual(run(DEFAULT_WORKSPACE), [])

    def test_every_tool_has_help(self):
        for script in sorted(p.name for p in TOOLS.glob("*.py") if p.name != "common.py"):
            with self.subTest(tool=script):
                result = cli(script, "--help")
                self.assertEqual(result.returncode, 0)
                self.assertIn("usage:", result.stdout)

    def test_no_hard_coded_absolute_paths_in_tools(self):
        for path in TOOLS.glob("*.py"):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("/Users/", text, path.name)
            self.assertNotIn("C:\\", text, path.name)


class IgnoreRuleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.rules = IgnoreRules.from_workspace(DEFAULT_WORKSPACE)

    def test_case_folder_ignored_but_template_tracked(self):
        base = "project_layer/projects/invoice_project/cases"
        self.assertTrue(self.rules.is_ignored(f"{base}/CASE-001/case.json"))
        self.assertFalse(self.rules.is_ignored(f"{base}/_templates/case.template.json"))

    def test_dataset_contents_ignored_but_manifest_tracked(self):
        base = "experiment_layer/datasets/invoice_set"
        self.assertTrue(self.rules.is_ignored(f"{base}/inputs/doc_001.txt"))
        self.assertTrue(self.rules.is_ignored(f"{base}/ground_truth.csv"))
        self.assertFalse(self.rules.is_ignored(f"{base}/manifest.json"))

    def test_readme_exceptions_and_unrelated_files(self):
        self.assertFalse(self.rules.is_ignored("analysis_layer/reports/README.md"))
        self.assertTrue(self.rules.is_ignored("analysis_layer/reports/summary_2026-11.md"))
        self.assertFalse(self.rules.is_ignored("service_layer/profiles/invoice_profile.json"))

    def test_child_of_ignored_folder_cannot_be_reincluded(self):
        rules = IgnoreRules(["secret/*", "!secret/keep/"])
        # secret/keep is re-included as a directory, so its file is tracked ...
        self.assertFalse(rules.is_ignored("secret/keep/file.txt"))
        # ... but a file inside a still-ignored sibling folder stays ignored.
        self.assertTrue(rules.is_ignored("secret/other/file.txt"))
        # git cannot re-include a file whose parent folder is ignored.
        blocked = IgnoreRules(["secret/", "!secret/keep/file.txt"])
        self.assertTrue(blocked.is_ignored("secret/keep/file.txt"))

    def test_comments_blank_lines_and_basename_patterns(self):
        rules = IgnoreRules(["# comment", "", "*.log"])
        self.assertTrue(rules.is_ignored("a/b/run.log"))
        self.assertFalse(rules.is_ignored("a/b/run.txt"))


class MirrorTests(WorkspaceTestCase):
    def test_changed_file_is_reported_with_both_hashes(self):
        ws = self.planted("drift")
        problems = check_mirror.check(ws)
        self.assertEqual(len(problems), 1)
        self.assertTrue(problems[0].startswith("[CHANGED] experiment_layer/config/profiles/invoice_profile.json"))
        self.assertIn("rule=mirror-equals-original", problems[0])
        self.assertIn("Fix:", problems[0])

    def test_missing_and_extra_files_are_reported(self):
        (self.ws / "experiment_layer/config/feature_configs/limits.json").unlink()
        (self.ws / "experiment_layer/config/profiles/handmade.json").write_text("{}\n", encoding="utf-8")
        problems = check_mirror.check(self.ws)
        self.assertEqual(sorted(p.split(":")[0] for p in problems),
                         ["[EXTRA] experiment_layer/config/profiles/handmade.json",
                          "[MISSING] experiment_layer/config/feature_configs/limits.json"])

    def test_write_restores_the_mirror_and_never_touches_originals(self):
        ws = self.planted("drift")
        (ws / "experiment_layer/config/profiles/handmade.json").write_text("{}\n", encoding="utf-8")
        originals = tree_hashes(ws / "service_layer")
        actions = check_mirror.write(ws)
        self.assertEqual(sorted(a.split()[0] for a in actions), ["[REMOVE]", "[WRITE]"])
        self.assertEqual(check_mirror.check(ws), [])
        self.assertEqual(tree_hashes(ws / "service_layer"), originals)

    def test_cli_exit_codes_and_status_word(self):
        ok = cli("check_mirror.py")
        self.assertEqual((ok.returncode, ok.stdout.strip().splitlines()[-1]), (0, "PASS"))
        ws = self.planted("drift")
        bad = cli("check_mirror.py", "--workspace", str(ws))
        self.assertEqual((bad.returncode, bad.stdout.strip().splitlines()[-1]), (1, "BLOCKED"))
        fixed = cli("check_mirror.py", "--workspace", str(ws), "--write")
        self.assertEqual((fixed.returncode, fixed.stdout.strip().splitlines()[-1]), (0, "PASS"))


class ProjectCopyTests(WorkspaceTestCase):
    def test_hand_edited_copy_is_drift(self):
        problems = check_project_copies.check(self.planted("copy-drift"))
        self.assertEqual(len(problems), 1)
        self.assertIn("edited by hand", problems[0])
        self.assertIn("rule=copy-equals-owner", problems[0])

    def test_changed_owner_makes_the_copy_stale_and_write_repairs_it(self):
        owner = self.ws / "experiment_layer/config/forms/invoice_form.json"
        owner.write_text(owner.read_text(encoding="utf-8").replace("0.8", "0.9"), encoding="utf-8")
        problems = check_project_copies.check(self.ws)
        self.assertEqual(len(problems), 1)
        self.assertIn("owner changed after the copy was made", problems[0])
        check_project_copies.write(self.ws)
        self.assertEqual(check_project_copies.check(self.ws), [])

    def test_stale_registry_hash_is_reported(self):
        registry_path = self.ws / "project_layer/projects/invoice_project/registry.json"
        registry = load_json(registry_path)
        registry["copies"][0]["sha256"] = "0" * 64
        write_json(registry_path, registry)
        problems = check_project_copies.check(self.ws)
        self.assertEqual(len(problems), 1)
        self.assertIn("rule=registry-current", problems[0])

    def test_unregistered_copy_is_reported(self):
        extra = self.ws / "project_layer/projects/invoice_project/config/extra.json"
        extra.write_text("{}\n", encoding="utf-8")
        problems = check_project_copies.check(self.ws)
        self.assertEqual(len(problems), 1)
        self.assertIn("rule=copy-registered", problems[0])

    def test_missing_copy_is_reported(self):
        (self.ws / "project_layer/projects/invoice_project/config/retry_policy.json").unlink()
        problems = check_project_copies.check(self.ws)
        self.assertIn("rule=copy-exists", problems[0])


class WorkspaceMapTests(WorkspaceTestCase):
    def edit_entry(self, target: str, **changes) -> None:
        data = load_json(self.ws / MAP_FILE)
        for entry in data["entries"]:
            if entry["path"] == target:
                entry.update(changes)
        write_json(self.ws / MAP_FILE, data)

    def test_unregistered_folder_is_named(self):
        problems = check_workspace_map.check(self.planted("unregistered-folder"), TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn("scratch_experiments", problems[0])
        self.assertIn("rule=no-unregistered-folder", problems[0])

    def test_missing_owner(self):
        problems = check_workspace_map.check(self.planted("missing-owner"), TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn("rule=owner-set", problems[0])

    def test_stale_entry_date_and_boundary(self):
        problems = check_workspace_map.check(self.planted("stale-map-date"), TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn("86 days old (limit 30)", problems[0])
        # exactly at the limit still passes; one day more fails
        self.edit_entry("docs", last_verified="2026-10-27")
        self.assertEqual(check_workspace_map.check(self.ws, TODAY), [])
        self.edit_entry("docs", last_verified="2026-10-26")
        self.assertEqual(len(check_workspace_map.check(self.ws, TODAY)), 1)

    def test_per_entry_max_age_override(self):
        # analysis_layer/reports has its own limit of 14 days
        self.edit_entry("analysis_layer/reports", last_verified="2026-11-05")
        problems = check_workspace_map.check(self.ws, TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn("(limit 14)", problems[0])

    def test_ignored_entry_that_is_really_tracked(self):
        ignore = self.ws / IGNORE_FILE
        ignore.write_text(ignore.read_text(encoding="utf-8").replace(".local/*\n", ""), encoding="utf-8")
        problems = check_workspace_map.check(self.ws, TODAY)
        self.assertTrue(any("rule=ignored-really-ignored" in p and p.startswith("[MAP] .local") for p in problems))

    def test_tracked_entry_that_is_partly_ignored(self):
        ignore = self.ws / IGNORE_FILE
        ignore.write_text(ignore.read_text(encoding="utf-8") + "docs/guide/*\n", encoding="utf-8")
        problems = check_workspace_map.check(self.ws, TODAY)
        self.assertTrue(any("rule=tracked-really-tracked" in p for p in problems))

    def test_restricted_folder_without_ignore_rule(self):
        problems = check_workspace_map.check(self.planted("ignored-but-tracked"), TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn("rule=restricted-ignored", problems[0])
        self.assertIn("cases", problems[0])

    def test_invalid_enums_and_dates_and_missing_path(self):
        self.edit_entry("docs", status="sleeping", git="sometimes", last_verified="26/11/2026")
        self.edit_entry("analysis_layer", path="analysis_gone")
        text = "\n".join(check_workspace_map.check(self.ws, TODAY))
        for rule in ("rule=status-valid", "rule=git-valid", "rule=last-verified-valid", "rule=path-exists"):
            self.assertIn(rule, text)

    def test_markdown_file_at_workspace_root(self):
        (self.ws / "NOTES.md").write_text("x\n", encoding="utf-8")
        problems = check_workspace_map.check(self.ws, TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn("rule=no-markdown-at-root", problems[0])

    def test_missing_map_file(self):
        (self.ws / MAP_FILE).unlink()
        problems = check_workspace_map.check(self.ws, TODAY)
        self.assertIn("rule=map-exists", problems[0])


class PrivacyTests(WorkspaceTestCase):
    def findings(self, text: str, values: list[str] | None = None) -> list[tuple[int, str]]:
        return [(line, rule) for line, rule, _ in check_privacy.scan_text(text, values or [])]

    def test_each_rule_fires(self):
        key_line = "api_key = " + "A1b2" * 6
        self.assertEqual(self.findings("job 123e4567-e89b-42d3-a456-426614174000"), [(1, "uuid")])
        self.assertEqual(self.findings(key_line), [(1, "key-like")])
        self.assertEqual(self.findings("see ZZZ-4821 for details"), [(1, "ticket-id")])
        self.assertEqual(self.findings("account 123456789012 here"), [(1, "twelve-digit")])
        self.assertEqual(self.findings("vendor Zephyr Holdings Ltd", ["zephyr holdings ltd"]),
                         [(1, "document-value")])

    def test_no_false_positives_on_standard_names_hashes_and_dates(self):
        text = "SHA-256 and UTF-8 and ISO-8601\n2026-11-26\n" + "ab12" * 16 + "\n1234567890123\nkey: short"
        self.assertEqual(self.findings(text), [])

    def test_line_numbers_are_reported(self):
        self.assertEqual(self.findings("ok\nok\nZZZ-4821\n"), [(3, "ticket-id")])

    def test_leak_is_found_and_the_value_is_masked(self):
        ws = self.planted("leak")
        problems, _ = check_privacy.check(ws)
        self.assertEqual(sorted(p.split("rule=")[1].split(":")[0] for p in problems), ["ticket-id", "uuid"])
        joined = "\n".join(problems)
        self.assertNotIn(plant.FAKE_UUID, joined)
        self.assertNotIn(plant.FAKE_TICKET, joined)
        self.assertIn("[masked, 36 chars]", joined)

    def test_cli_output_never_contains_the_matched_values(self):
        for fault, secrets in (("leak", (plant.FAKE_UUID, plant.FAKE_TICKET)),
                               ("leak-value", (plant.FAKE_VALUE,))):
            with self.subTest(fault=fault):
                ws = self.planted(fault)
                result = cli("check_privacy.py", "--workspace", str(ws))
                self.assertEqual(result.returncode, 1)
                self.assertTrue(result.stdout.strip().endswith("FAIL"))
                self.assertIn("docs/troubleshooting.md:", result.stdout)
                for secret in secrets:
                    self.assertNotIn(secret, result.stdout + result.stderr)

    def test_ignored_files_are_not_scanned(self):
        case = self.ws / "project_layer/projects/invoice_project/cases/CASE-001/case.json"
        case.write_text(f'{{"job": "{plant.FAKE_UUID}", "ticket": "{plant.FAKE_TICKET}"}}\n', encoding="utf-8")
        self.assertEqual(check_privacy.check(self.ws)[0], [])

    def test_missing_values_file_is_a_note_not_a_failure(self):
        (self.ws / ".local/document_values.txt").unlink()
        problems, notes = check_privacy.check(self.ws)
        self.assertEqual(problems, [])
        self.assertTrue(notes and notes[0].startswith("[NOTE]"))

    def test_binary_files_are_skipped(self):
        (self.ws / "docs/blob.bin").write_bytes(b"\xff\xfe\x00\x01")
        self.assertEqual(check_privacy.check(self.ws)[0], [])


class DocsTests(WorkspaceTestCase):
    def write_page(self, name: str, text: str) -> None:
        (self.ws / "docs" / name).write_text(text, encoding="utf-8")

    def test_stale_page(self):
        problems = check_docs.check(self.planted("stale-doc"), TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn("117 days old (limit 30)", problems[0])

    def test_freshness_boundary_and_custom_limit(self):
        self.write_page("a.md", "---\nlast_reviewed: 2026-10-27\n---\n# A\n")
        self.assertEqual(check_docs.check(self.ws, TODAY), [])
        self.write_page("a.md", "---\nlast_reviewed: 2026-10-26\n---\n# A\n")
        self.assertEqual(len(check_docs.check(self.ws, TODAY)), 1)
        self.assertEqual(check_docs.check(self.ws, TODAY, max_age_days=60), [])

    def test_dead_reference_reports_line_number(self):
        problems = check_docs.check(self.planted("dead-ref"), TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn("docs/guide/change_a_profile.md:7:", problems[0])
        self.assertIn("rule=path-exists", problems[0])

    def test_missing_front_matter(self):
        self.write_page("b.md", "# No front matter\n")
        problems = check_docs.check(self.ws, TODAY)
        self.assertEqual(len(problems), 1)
        self.assertIn("rule=front-matter", problems[0])

    def test_fenced_code_urls_and_placeholders_are_not_path_references(self):
        self.write_page("c.md", "---\nlast_reviewed: 2026-11-20\n---\n# C\n```\n`nope/missing.txt`\n```\n"
                                "See `https://example.invalid/x`, `<ticket>/case.json`, `cases/*` and `README`.\n")
        self.assertEqual(check_docs.check(self.ws, TODAY), [])

    def test_reference_escaping_the_workspace_is_rejected(self):
        self.write_page("d.md", "---\nlast_reviewed: 2026-11-20\n---\n# D\nSee `../demo_workspace/docs/README.md`.\n")
        self.assertEqual(len(check_docs.check(self.ws, TODAY)), 1)


class HealthRunnerTests(WorkspaceTestCase):
    def test_clean_run_prints_table_and_exits_zero(self):
        result = cli("run_health_checks.py", "--today", TODAY_ARG)
        self.assertEqual(result.returncode, 0)
        for name in ("mirror", "project-copies", "workspace-map", "privacy", "docs"):
            self.assertRegex(result.stdout, rf"(?m)^{name}\s+PASS\s+0$")
        self.assertTrue(result.stdout.strip().endswith("OVERALL: PASS"))

    def test_failing_check_sets_exit_one_and_shows_details(self):
        ws = self.planted("drift")
        result = cli("run_health_checks.py", "--workspace", str(ws), "--today", TODAY_ARG)
        self.assertEqual(result.returncode, 1)
        self.assertRegex(result.stdout, r"(?m)^mirror\s+BLOCKED\s+1$")
        self.assertIn("--- mirror ---", result.stdout)
        self.assertTrue(result.stdout.strip().endswith("OVERALL: FAIL"))

    def test_pre_commit_runs_only_the_cheap_subset_and_names_the_rest(self):
        result = cli("run_health_checks.py", "--pre-commit", "--today", TODAY_ARG)
        self.assertEqual(result.returncode, 0)
        rows = [line.split()[0] for line in result.stdout.splitlines()[2:5]]
        self.assertEqual(rows, ["workspace-map", "privacy", "docs"])
        self.assertNotRegex(result.stdout, r"(?m)^mirror\s")
        self.assertIn("Not run by --pre-commit: mirror, project-copies", result.stdout)

    def test_pre_commit_misses_drift_but_catches_a_leak(self):
        drift = cli("run_health_checks.py", "--pre-commit", "--workspace", str(self.planted("drift")),
                    "--today", TODAY_ARG)
        self.assertEqual(drift.returncode, 0)  # the known gap: run the full check before pushing
        leak = cli("run_health_checks.py", "--pre-commit", "--workspace", str(self.planted("leak")),
                   "--today", TODAY_ARG)
        self.assertEqual(leak.returncode, 1)

    def test_output_is_deterministic(self):
        first = cli("run_health_checks.py", "--today", TODAY_ARG).stdout
        second = cli("run_health_checks.py", "--today", TODAY_ARG).stdout
        self.assertEqual(first, second)

    def test_bad_usage_exits_two(self):
        self.assertEqual(cli("run_health_checks.py", "--workspace", str(self.tmp / "nope")).returncode, 2)
        self.assertEqual(cli("run_health_checks.py", "--today", "yesterday").returncode, 2)
        self.assertEqual(cli("check_mirror.py", "--workspace", str(self.tmp / "nope")).returncode, 2)


class PlantTests(WorkspaceTestCase):
    def test_each_fault_trips_exactly_the_expected_checks(self):
        self.assertEqual(set(EXPECTED_FAILURES), set(plant.FAULTS))
        for fault, expected in EXPECTED_FAILURES.items():
            with self.subTest(fault=fault):
                ws = self.planted(fault)
                failing = {name for name, run in CHECKS.items() if run(ws)}
                self.assertEqual(failing, expected)

    def test_original_workspace_is_never_modified(self):
        before = tree_hashes(DEFAULT_WORKSPACE)
        for fault in plant.FAULTS:
            self.planted(fault)
        self.assertEqual(tree_hashes(DEFAULT_WORKSPACE), before)

    def test_cli_plants_a_copy_and_prints_the_expected_check(self):
        out = self.tmp / "cli_copy"
        result = cli("plant.py", "drift", "--out", str(out))
        self.assertEqual(result.returncode, 0)
        self.assertIn("check_mirror.py", result.stdout)
        self.assertTrue((out / MAP_FILE).is_file())

    def test_refuses_non_empty_out_unknown_fault_and_out_inside_workspace(self):
        busy = self.tmp / "busy"
        busy.mkdir()
        (busy / "file.txt").write_text("x\n", encoding="utf-8")
        self.assertEqual(cli("plant.py", "drift", "--out", str(busy)).returncode, 2)
        self.assertEqual(cli("plant.py", "no-such-fault", "--out", str(self.tmp / "x")).returncode, 2)
        inside = DEFAULT_WORKSPACE / "inside_copy"
        self.assertEqual(cli("plant.py", "drift", "--out", str(inside)).returncode, 2)
        self.assertFalse(inside.exists())

    def test_list_names_every_fault(self):
        result = cli("plant.py", "--list")
        self.assertEqual(result.returncode, 0)
        for fault in plant.FAULTS:
            self.assertIn(fault, result.stdout)


class ExpectedOutputTests(unittest.TestCase):
    def test_expected_output_file_matches_real_output(self):
        result = cli("capture_expected.py", "--check")
        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    unittest.main()
