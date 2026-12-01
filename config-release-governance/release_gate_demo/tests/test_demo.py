"""Tests for the release gate demo. Standard library only, fully deterministic.

Run from the demo root:  python3 -B -m unittest discover -s tests
"""

from __future__ import annotations

import contextlib
import io
import shutil
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

DEMO_ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(DEMO_ROOT / "tools"))

import capture_expected  # noqa: E402
import check_parity  # noqa: E402
import common  # noqa: E402
import faults  # noqa: E402
import gate  # noqa: E402
import gitsim  # noqa: E402
import job  # noqa: E402
import parity  # noqa: E402
import promote_check  # noqa: E402
import push  # noqa: E402
import rollback  # noqa: E402
import run_demo  # noqa: E402
import safe_push  # noqa: E402
import seed  # noqa: E402
import snapshot  # noqa: E402
import store as store_mod  # noqa: E402
from common import DemoError  # noqa: E402
from gitsim import Repo  # noqa: E402
from store import Store  # noqa: E402


def cli(*argv: str) -> tuple[int, str]:
    """Run run_demo.main in-process; return (exit code, stdout)."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(io.StringIO()):
        code = run_demo.main(list(argv))
    return code, buffer.getvalue()


class WorkCase(unittest.TestCase):
    def setUp(self):
        self.work = Path(tempfile.mkdtemp(prefix="gate_demo_test_"))
        self.addCleanup(shutil.rmtree, self.work, ignore_errors=True)
        seed.build_world(self.work)

    def uat_ready(self, code: bool = True) -> Repo:
        """develop promoted to uat, uat checked out, optionally with the new code deployed."""
        return faults._prep(self.work, code_uat=code)

    def push(self, env, login, ticket, profile, folder, confirm=True, between=None):
        lines: list[str] = []
        res = safe_push.safe_push(self.work, env, login, ticket, profile, folder, confirm, out=lines.append, between=between)
        return res, lines

    def store(self, env: str) -> Store:
        return Store.load(self.work, env)


class CommonTests(unittest.TestCase):
    def test_item_key_profile_and_feature(self):
        self.assertEqual(common.item_key({"profile_id": "p1"}), "p1")
        self.assertEqual(common.item_key({"pk": "c#d", "sk": "*#x"}), "c#d|*#x")

    def test_diff_items_reports_keys_not_values(self):
        a = [{"profile_id": "p1", "v": 1}, {"profile_id": "p2", "v": 1}]
        b = [{"profile_id": "p2", "v": 2}, {"profile_id": "p3", "v": 1}]
        self.assertEqual(common.diff_items(a, b), {"only_left": ["p1"], "only_right": ["p3"], "changed": ["p2"]})

    def test_canonical_json_is_sorted_and_stable(self):
        self.assertEqual(common.canonical_json({"b": 1, "a": 2}), common.canonical_json({"a": 2, "b": 1}))

    def test_env_branch_mapping(self):
        self.assertEqual(common.ENV_BRANCH, {"dev": "develop", "uat": "uat", "prod": "main"})


class StoreTests(unittest.TestCase):
    def test_put_is_whole_item_upsert(self):
        s = Store("dev")
        item = store_mod.make_profile_item("p1", {"a": 1, "b": 2})
        self.assertEqual(s.put("profiles", item), "created")
        self.assertEqual(s.put("profiles", store_mod.make_profile_item("p1", {"a": 9})), "replaced")
        self.assertEqual(s.get("profiles", "p1")["payload"], {"a": 9})  # no merge of the old key b

    def test_store_has_no_delete(self):
        self.assertFalse(any(name for name in dir(Store) if "delete" in name or "remove" in name))

    def test_constant_version_stamp(self):
        p = store_mod.make_profile_item("p1", {})
        f = store_mod.make_feature_item("c1", "form_a", "*", "extraction", {})
        self.assertEqual((p["version"], f["version"]), ("1.0", "1.0"))
        self.assertTrue(p["enabled"] and f["enabled"])

    def test_scan_filter_is_substring_of_item_json(self):
        s = Store("dev")
        s.put("profiles", store_mod.make_profile_item("form_a.profile_v1", {"x": 1}))
        s.put("profiles", store_mod.make_profile_item("form_b.profile_v1", {"x": "form_a"}))
        self.assertEqual(len(s.scan("profiles", ["form_a"])), 2)  # the second mentions form_a in its payload
        self.assertEqual(len(s.scan("profiles", ["form_b"])), 1)

    def test_unknown_environment(self):
        with self.assertRaises(DemoError):
            Store("staging")

    def test_raw_delete_is_outside_the_class(self):
        s = Store("dev")
        s.put("profiles", store_mod.make_profile_item("p1", {}))
        self.assertTrue(store_mod.raw_delete_via_cli(s, "profiles", "p1"))
        self.assertEqual(s.count("profiles"), 0)


class GitsimTests(unittest.TestCase):
    def test_fast_forward_ok_and_refused(self):
        r = seed.base_repo()
        r.fast_forward("uat", "develop")
        self.assertEqual(r.tip("uat"), r.tip("develop"))
        r2 = seed.scenario_repo("blocked_uat_only")
        with self.assertRaises(DemoError):
            r2.fast_forward("uat", "develop")

    def test_rebased_copy_has_new_id_same_content(self):
        r = seed.scenario_repo("blocked_rebased_copy")
        copy_id = r.branches["uat"][-1]
        orig = r.commits[copy_id]["copy_of"]
        self.assertNotEqual(copy_id, orig)
        self.assertEqual(r.commits[copy_id]["files"], r.commits[orig]["files"])
        self.assertEqual(r.commits[copy_id]["subject"], r.commits[orig]["subject"])

    def test_merge_no_ff_adds_commit_target_only(self):
        r = seed.scenario_repo("merged_no_ff")
        self.assertEqual(len(r.only_on("uat", "develop")), 1)

    def test_back_merge_fast_forwards(self):
        r = seed.scenario_repo("after_back_merge")
        self.assertEqual(r.tip("uat"), r.tip("develop"))

    def test_tree_applies_commits_in_order(self):
        r = seed.base_repo()
        self.assertEqual(r.tree("uat")["bundled_profiles/form_a.profile_v1.json"]["hints"], "hint set 2")
        self.assertEqual(r.tree("main")["bundled_profiles/form_a.profile_v1.json"]["hints"], "hint set 1")

    def test_working_tree_includes_uncommitted_edit(self):
        r = seed.base_repo()
        r.edit_file("bundled_profiles/form_a.profile_v1.json", {"dpi": 1})
        self.assertEqual(r.working_tree()["bundled_profiles/form_a.profile_v1.json"], {"dpi": 1})
        self.assertNotEqual(r.tree("develop")["bundled_profiles/form_a.profile_v1.json"], {"dpi": 1})

    def test_ticket_tags(self):
        self.assertEqual(gitsim.tickets_in("TKT-A: x and TKT-B"), ["TKT-A", "TKT-B"])
        self.assertEqual(gitsim.tickets_in("no ticket here"), [])

    def test_unknown_branch(self):
        with self.assertRaises(DemoError):
            seed.base_repo().tip("nope")


class PromoteTests(unittest.TestCase):
    def verdict(self, name: str, tickets: str | None = None) -> dict:
        t = seed.SCENARIO_TICKETS[name] if tickets is None else tickets
        return promote_check.assess(seed.scenario_repo(name), "develop", "uat", [x for x in t.split(",") if x])

    def test_safe(self):
        self.assertEqual(self.verdict("safe")["verdict"], "SAFE")

    def test_review_lists_other_ticket(self):
        r = self.verdict("review")
        self.assertEqual((r["verdict"], len(r["unexpected"])), ("REVIEW", 1))

    def test_nothing(self):
        self.assertEqual(self.verdict("nothing")["verdict"], "NOTHING")

    def test_blocked_rebased_copy(self):
        r = self.verdict("blocked_rebased_copy")
        self.assertEqual((r["verdict"], r["target_only_count"]), ("BLOCKED", 1))

    def test_blocked_uat_only(self):
        self.assertEqual(self.verdict("blocked_uat_only")["verdict"], "BLOCKED")

    def test_blocked_after_merge_commit_and_nothing_after_back_merge(self):
        self.assertEqual(self.verdict("merged_no_ff")["verdict"], "BLOCKED")
        self.assertEqual(self.verdict("after_back_merge")["verdict"], "NOTHING")

    def test_blocked_is_tested_before_nothing(self):
        r = self.verdict("merged_no_ff")
        self.assertEqual(len(r["promoted"]), 0)  # nothing to promote, yet BLOCKED wins
        self.assertEqual(r["verdict"], "BLOCKED")

    def test_ticket_test_runs_only_with_a_ticket_list(self):
        self.assertEqual(self.verdict("review", "")["verdict"], "SAFE")
        self.assertEqual(self.verdict("review", "TKT-B,TKT-C")["verdict"], "REVIEW")

    def test_exit_codes(self):
        codes = {}
        for name in seed.SCENARIO_NOTES:
            codes[name] = cli("--work", str(tempfile.mkdtemp()), "promote", "--scenario", name)[0]
        self.assertEqual(codes, {"safe": 0, "review": 0, "nothing": 1, "blocked_rebased_copy": 1,
                                 "blocked_uat_only": 1, "merged_no_ff": 1, "after_back_merge": 1})

    def test_description_lists_at_most_40_commits(self):
        r = seed.base_repo()
        for i in range(60):
            r.commit("develop", f"TKT-B: c{i}", {})
        res = promote_check.assess(r, "develop", "uat", ["TKT-B"])
        text = promote_check.render_description(res, ["TKT-B"])
        self.assertIn("and 22 more", text)  # 62 promoted, 40 listed
        section = text.split("### Commits promoted")[1].split("###")[0]
        listed = [ln for ln in section.splitlines() if ln.startswith("- ") and "more" not in ln]
        self.assertEqual(len(listed), 40)

    def test_description_is_cut_at_4000_characters(self):
        r = seed.base_repo()
        for i in range(60):
            r.commit("develop", f"TKT-B: commit number {i} " + "x" * 120, {})
        res = promote_check.assess(r, "develop", "uat", ["TKT-B"])
        self.assertLessEqual(len(promote_check.render_description(res, ["TKT-B"])), 4000)

    def test_unknown_branch_is_usage_error(self):
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        seed.build_world(work)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(promote_check.main(["--work", str(work), "--source", "nope"]), 2)

    def test_write_description(self):
        work = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        seed.build_world(work)
        out = work / "pr.md"
        with contextlib.redirect_stdout(io.StringIO()):
            code = promote_check.main(["--work", str(work), "--tickets", "TKT-B,TKT-C", "--write-description", str(out)])
        self.assertEqual(code, 0)
        self.assertIn("Verdict: **SAFE**", out.read_text())


class PushTests(WorkCase):
    def test_profile_dry_run_writes_nothing(self):
        before = self.store("uat").data
        lines: list[str] = []
        code = push.run_profile(self.work, "uat", "form_c.profile_v1", True, lines.append)
        self.assertEqual(code, 0)
        self.assertEqual(self.store("uat").data, before)
        self.assertTrue(any("[dry-run] PUT" in ln for ln in lines))

    def test_profile_push_is_upsert_with_constant_version(self):
        push.run_profile(self.work, "uat", "form_c.profile_v1", False, lambda m: None)
        item = self.store("uat").get("profiles", "form_c.profile_v1")
        self.assertEqual(item["version"], "1.0")

    def test_missing_profile_exit_1(self):
        self.assertEqual(push.run_profile(self.work, "uat", "nope", False, lambda m: None), 1)

    def test_feature_filter_is_exact_folder(self):
        tree = Repo.load(self.work / "repo.json").working_tree()
        self.assertEqual(len(push.collect_feature_items(tree, "c1#form_a")), 2)
        self.assertEqual(len(push.collect_feature_items(tree, "form_a")), 0)  # substring does not match

    def test_feature_push_without_filter_uploads_every_folder(self):
        tree = Repo.load(self.work / "repo.json").working_tree()
        self.assertEqual(len(push.collect_feature_items(tree)), 8)

    def test_push_never_deletes(self):
        before = set(self.store("dev").keys("features"))
        push.run_features(self.work, "dev", "c1#form_a", False, lambda m: None)
        self.assertTrue(before <= set(self.store("dev").keys("features")))

    def test_login_decides_the_target(self):
        push.run_profile(self.work, "prod", "form_c.profile_v1", False, lambda m: None)
        self.assertIsNotNone(self.store("prod").get("profiles", "form_c.profile_v1"))
        self.assertIsNone(self.store("uat").get("profiles", "form_c.profile_v1"))

    def test_push_does_not_check_the_branch(self):
        repo = Repo.load(self.work / "repo.json")
        self.assertEqual(repo.checkout_branch, "develop")  # develop content goes to uat, no check
        self.assertEqual(push.run_profile(self.work, "uat", "form_c.profile_v1", False, lambda m: None), 0)

    def test_cli_requires_login(self):
        with self.assertRaises(SystemExit):
            with contextlib.redirect_stderr(io.StringIO()):
                push.main(["--work", str(self.work), "profile"])


class SnapshotTests(WorkCase):
    def test_backup_counts_and_manifest(self):
        out = self.work / "b"
        manifest = snapshot.backup(self.store("uat"), ["form_a"], out, "T", "before", self.work, out=lambda m: None)
        self.assertEqual(manifest["counts"], {"profiles": 1, "features": 2})
        self.assertTrue((out / "manifest.json").is_file())

    def test_backup_filter_matches_any(self):
        manifest = snapshot.backup(self.store("uat"), ["form_a", "form_b"], self.work / "b", "T", "x", self.work, out=lambda m: None)
        self.assertEqual(manifest["counts"], {"profiles": 2, "features": 4})

    def test_diff_identical_exit_0_and_changed_exit_1(self):
        s = self.store("uat")
        a, b = self.work / "a", self.work / "b"
        snapshot.backup(s, ["form_a"], a, "T", "a", self.work, out=lambda m: None)
        snapshot.backup(s, ["form_a"], b, "T", "b", self.work, out=lambda m: None)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(snapshot.main(["--work", str(self.work), "diff", str(a), str(b)]), 0)
        s.put("profiles", store_mod.make_profile_item("form_a.profile_v1", {"dpi": 1}))
        c = self.work / "c"
        snapshot.backup(s, ["form_a"], c, "T", "c", self.work, out=lambda m: None)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(snapshot.main(["--work", str(self.work), "diff", str(a), str(c)]), 1)

    def test_diff_of_two_empty_folders_warns(self):
        a, b = self.work / "a", self.work / "b"
        for d in (a, b):
            snapshot.backup(self.store("uat"), ["no_such_form"], d, "T", "x", self.work, out=lambda m: None)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = snapshot.main(["--work", str(self.work), "diff", str(a), str(b)])
        self.assertEqual(code, 0)
        self.assertIn("proves nothing", buf.getvalue())

    def test_diff_never_prints_values(self):
        a, b = self.work / "a", self.work / "b"
        s = self.store("uat")
        snapshot.backup(s, ["form_a"], a, "T", "a", self.work, out=lambda m: None)
        s.put("profiles", store_mod.make_profile_item("form_a.profile_v1", {"hints": "SECRET-VALUE"}))
        snapshot.backup(s, ["form_a"], b, "T", "b", self.work, out=lambda m: None)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            snapshot.main(["--work", str(self.work), "diff", str(a), str(b)])
        self.assertNotIn("SECRET-VALUE", buf.getvalue())


class SafePushTests(WorkCase):
    def test_refuses_login_mismatch(self):
        self.uat_ready()
        res, _ = self.push("uat", "prod", "T", "form_c.profile_v1", "c1#form_c")
        self.assertEqual((res["outcome"], res["step"]), ("refused", 1))

    def test_refuses_wrong_branch(self):
        res, _ = self.push("uat", "uat", "T", "form_c.profile_v1", "c1#form_c")  # checkout is develop
        self.assertEqual((res["outcome"], res["step"]), ("refused", 2))

    def test_refuses_dirty_checkout(self):
        repo = self.uat_ready()
        repo.edit_file("bundled_profiles/form_a.profile_v1.json", {"dpi": 1})
        repo.save(self.work / "repo.json")
        res, _ = self.push("uat", "uat", "T", "form_a.profile_v1", "c1#form_a")
        self.assertEqual((res["outcome"], res["step"]), ("refused", 2))

    def test_refuses_missing_filter(self):
        self.uat_ready()
        res, _ = self.push("uat", "uat", "T", "form_c.profile_v1", None)
        self.assertEqual((res["outcome"], res["step"]), ("refused", 3))

    def test_refuses_code_not_live(self):
        self.uat_ready(code=False)
        res, _ = self.push("uat", "uat", "T", "form_b.profile_v1", "c1#form_b")
        self.assertEqual((res["outcome"], res["step"]), ("refused", 4))

    def test_refusal_writes_nothing(self):
        self.uat_ready(code=False)
        before = self.store("uat").data
        self.push("uat", "uat", "T", "form_b.profile_v1", "c1#form_b")
        self.assertEqual(self.store("uat").data, before)
        self.assertFalse((self.work / "evidence").exists())

    def test_dry_run_is_default_and_writes_nothing(self):
        self.uat_ready()
        before = self.store("uat").data
        res, lines = self.push("uat", "uat", "T", "form_c.profile_v1", "c1#form_c", confirm=False)
        self.assertEqual(res["outcome"], "dry_run")
        self.assertEqual(self.store("uat").data, before)
        self.assertEqual(len(res["plan"]["new"]), 3)
        self.assertTrue(any("DRY RUN ONLY" in ln for ln in lines))

    def test_verified_push_and_backup_holds_the_old_state(self):
        self.uat_ready()
        old = self.store("uat").get("profiles", "form_b.profile_v1")
        res, _ = self.push("uat", "uat", "TKT-C", "form_b.profile_v1", "c1#form_b")
        self.assertEqual(res["outcome"], "verified")
        saved = common.read_json(snapshot.evidence_dir(self.work, "TKT-C", "before", "uat") / "profile_table.json")
        self.assertEqual(saved, [old])
        self.assertNotEqual(self.store("uat").get("profiles", "form_b.profile_v1"), old)

    def test_read_back_flags_a_second_writer(self):
        self.uat_ready()

        def other_writer(work: Path) -> None:
            s = Store.load(work, "uat")
            s.put("features", store_mod.make_feature_item("c1", "form_c", "*", "extra", {"x": 1}))
            s.save(work)

        res, _ = self.push("uat", "uat", "T", "form_c.profile_v1", "c1#form_c", between=other_writer)
        self.assertEqual(res["outcome"], "verification_failed")
        self.assertIn(8, res["failed"])

    def test_type_bug_passes_read_back_but_fails_the_job(self):
        faults._stage_type(self.work)
        res, _ = self.push("uat", "uat", "TKT-D", "form_b.profile_v1", "c1#form_b")
        self.assertEqual((res["outcome"], res["failed"]), ("verification_failed", [9]))

    def test_exit_codes(self):
        self.uat_ready()
        self.assertEqual(self.push("uat", "uat", "T", "form_c.profile_v1", None)[0]["exit"], 1)
        self.assertEqual(self.push("uat", "uat", "T", "form_c.profile_v1", "c1#form_c")[0]["exit"], 0)


class ParityTests(WorkCase):
    def test_env_against_itself_is_identical(self):
        lines: list[str] = []
        self.assertEqual(parity.compare_envs(self.work, "uat", "uat", lines.append), 0)

    def test_dev_and_uat_differ(self):
        self.assertEqual(parity.compare_envs(self.work, "dev", "uat", lambda m: None), 1)

    def test_git_parity_identical_before_hand_edit_and_differs_after(self):
        self.assertEqual(parity.compare_git(self.work, "uat", "uat", lambda m: None), 0)
        self.assertEqual(parity.compare_git(self.work, "prod", "main", lambda m: None), 1)  # the hand edit

    def test_git_parity_without_ref_uses_the_working_tree_with_uncommitted_edits(self):
        repo = Repo.load(self.work / "repo.json")
        repo.checkout("uat")
        repo.edit_file("bundled_profiles/form_a.profile_v1.json", {"dpi": 1, "max_pages": 1, "hints": "x"})
        repo.save(self.work / "repo.json")
        self.assertEqual(parity.compare_git(self.work, "uat", "uat", lambda m: None), 0)  # the ref ignores the edit
        self.assertEqual(parity.compare_git(self.work, "uat", None, lambda m: None), 1)  # the working tree does not

    def test_parity_prints_no_values(self):
        lines: list[str] = []
        parity.compare_envs(self.work, "dev", "uat", lines.append)
        self.assertFalse(any("hint set" in ln for ln in lines))

    def test_check_profile_passes_and_fails_missing(self):
        self.assertEqual(parity.check_profile(self.work, "uat", "form_a.profile_v1", False, lambda m: None)[0], 0)
        code, errors = parity.check_profile(self.work, "uat", "form_c.profile_v1", False, lambda m: None)
        self.assertEqual(code, 1)
        self.assertTrue(errors[0].startswith("MISSING"))

    def test_check_profile_compare_local_names_differing_keys(self):
        repo = Repo.load(self.work / "repo.json")
        repo.checkout("develop")
        repo.save(self.work / "repo.json")
        code, errors = parity.check_profile(self.work, "uat", "form_b.profile_v1", True, lambda m: None)
        self.assertEqual(code, 1)
        self.assertIn("hints", errors[0])

    def test_check_profile_does_not_cover_feature_configs(self):
        push.run_profile(self.work, "uat", "form_c.profile_v1", False, lambda m: None)
        self.assertEqual(parity.check_profile(self.work, "uat", "form_c.profile_v1", True, lambda m: None)[0], 0)
        self.assertTrue(job.service_job(self.store("uat"), "form_c.profile_v1", "c1#form_c"))


class RollbackTests(WorkCase):
    def staged(self, ticket="TKT-B", profile="form_c.profile_v1", folder="c1#form_c"):
        self.uat_ready()
        res, _ = self.push("uat", "uat", ticket, profile, folder)
        self.assertEqual(res["outcome"], "verified")
        return (snapshot.evidence_dir(self.work, ticket, "before", "uat"),
                snapshot.evidence_dir(self.work, ticket, "after", "uat"))

    def test_dry_run_is_default(self):
        before, post = self.staged()
        data = self.store("uat").data
        res = rollback.restore(self.work, "uat", before, post, False, out=lambda m: None)
        self.assertEqual(res["outcome"], "dry_run")
        self.assertEqual(self.store("uat").data, data)

    def test_new_form_leaves_leftovers(self):
        before, post = self.staged()
        res = rollback.restore(self.work, "uat", before, post, True, out=lambda m: None)
        self.assertEqual((res["outcome"], len(res["leftovers"])), ("leftovers", 3))
        self.assertEqual(res["leftovers"][0], "form_c.profile_v1")
        self.assertFalse(job.service_job(self.store("uat"), "form_c.profile_v1", "c1#form_c"))  # still live

    def test_delete_leftovers_is_a_separate_explicit_step(self):
        before, post = self.staged()
        res = rollback.restore(self.work, "uat", before, post, True, True, out=lambda m: None)
        self.assertEqual(res["outcome"], "clean")
        self.assertEqual(len(res["deleted"]), 3)

    def test_changed_item_is_put_back_clean(self):
        before, post = self.staged("TKT-C", "form_b.profile_v1", "c1#form_b")
        old = common.read_json(before / "profile_table.json")[0]
        res = rollback.restore(self.work, "uat", before, post, True, out=lambda m: None)
        self.assertEqual(res["outcome"], "clean")
        self.assertEqual(self.store("uat").get("profiles", "form_b.profile_v1"), old)

    def test_stale_backup_is_refused_with_a_read_back_folder(self):
        before, post = faults._stage_stale(self.work)
        res = rollback.restore(self.work, "uat", before, post, True, out=lambda m: None)
        self.assertEqual((res["outcome"], res["stale"]), ("refused_stale", ["form_a.profile_v1"]))

    def test_without_read_back_folder_a_stale_restore_overwrites_silently(self):
        before, _ = faults._stage_stale(self.work)
        res = rollback.restore(self.work, "uat", before, None, True, out=lambda m: None)
        self.assertEqual(res["outcome"], "clean")
        self.assertEqual(self.store("uat").get("profiles", "form_a.profile_v1")["payload"]["hints"], "hint set 2")

    def test_backup_of_another_environment_is_refused(self):
        before, post = self.staged()
        res = rollback.restore(self.work, "prod", before, post, True, out=lambda m: None)
        self.assertEqual(res["outcome"], "refused_env")


class GateTests(unittest.TestCase):
    def test_pass_scenario_numbers(self):
        r = gate.evaluate_form(gate.scenarios()["pass"]["forms"]["form_a"])
        self.assertEqual((r["d_aa"], r["d_pu"], r["allowance"]), (Fraction(3, 200), Fraction(9, 400), Fraction(1, 40)))
        self.assertEqual((r["flips"], r["flip_limit"], r["verdict"]), (6, 6, "PASS"))

    def test_confirmed_flip_fails_clause_2_only(self):
        r = gate.evaluate_form(gate.scenarios()["confirmed_flip"]["forms"]["form_a"])
        self.assertEqual(r["verdict"], "FAIL")
        self.assertEqual([c for c, ok in r["clauses"].items() if not ok], ["2 no confirmed field correct -> wrong"])

    def test_drift_fails_clauses_1_and_3(self):
        r = gate.evaluate_form(gate.scenarios()["drift"]["forms"]["form_a"])
        failed = [c[0] for c, ok in r["clauses"].items() if not ok]
        self.assertEqual(failed, ["1", "3"])

    def test_lenient_noise_passes_with_20_flips(self):
        r = gate.evaluate_form(gate.scenarios()["lenient_noise"]["forms"]["form_a"])
        self.assertEqual((r["verdict"], r["flips"]), ("PASS", 20))

    def test_clause_1_boundary_is_inclusive(self):
        uat = {c: [gate.OK, gate.OK, "w1"] for c in range(100, 106)}
        prod = {**{c: "w1" for c in range(100, 103)}, **{c: "w2" for c in range(200, 207)}}
        r = gate.evaluate_form(gate.make_form(uat_overrides=uat, prod_overrides=prod))
        self.assertEqual(r["d_pu"], r["allowance"])
        self.assertTrue(r["clauses"]["1 d_PU <= d_AA + max(1 pp, 2 cells)"])

    def test_clause_1_fails_just_above_the_boundary(self):
        uat = {c: [gate.OK, gate.OK, "w1"] for c in range(100, 106)}
        prod = {**{c: "w1" for c in range(100, 103)}, **{c: "w2" for c in range(200, 208)}}
        r = gate.evaluate_form(gate.make_form(uat_overrides=uat, prod_overrides=prod))
        self.assertGreater(r["d_pu"], r["allowance"])

    def test_floor_of_two_cells_beats_one_point_on_small_forms(self):
        r = gate.evaluate_form(gate.make_form(n=100, prod_overrides={50: "w1", 51: "w1"}, unrepeated_cells=0))
        self.assertEqual(r["allowance"], Fraction(2, 100))  # max(1 pp, 2 cells) with n = 100 is 2 %
        r = gate.evaluate_form(gate.make_form(n=1000, unrepeated_cells=0))
        self.assertEqual(r["allowance"], Fraction(1, 100))  # 1 pp wins when 2 cells are only 0.2 %

    def test_two_repeats_are_undecided_exit_3(self):
        code, out = cli("gate", "run", "--scenario", "two_repeats")
        self.assertEqual(code, 3)
        self.assertIn("UNDECIDED", out)

    def test_exit_codes_of_scenarios(self):
        codes = {n: cli("gate", "run", "--scenario", n)[0] for n in gate.scenarios()}
        self.assertEqual(codes, {"pass": 0, "confirmed_flip": 1, "drift": 1, "lenient_noise": 0,
                                 "no_repeats_signal": 0, "two_repeats": 3})

    def test_cells_without_repeats_are_cannot_tell(self):
        code, out = cli("gate", "run", "--scenario", "no_repeats_signal")
        self.assertIn("cannot tell run-to-run variation from a change", out)
        self.assertEqual(code, 0)

    def test_unknown_scenario_is_usage_error(self):
        self.assertEqual(cli("gate", "run", "--scenario", "nope")[0], 2)

    def test_worked_example_matches_page_5(self):
        r = gate.worked_example(400, 6, 9, 390)
        self.assertEqual((r["d_aa"], r["d_pu"], r["allowance"], r["flip_limit"]), (Fraction(3, 200), Fraction(9, 400), Fraction(1, 40), 6))

    def test_worked_example_cli_output(self):
        code, out = cli("gate", "worked-example")[:2]
        self.assertEqual(code, 0)
        for text in ("6/400 = 1.50 %", "9/400 = 2.25 %", "= 2.50 %", "ceil(d_AA x 390) = 6",
                     "stable cells = cells that do not change between repeats", "at most 9 cells can be unstable"):
            self.assertIn(text, out)
        self.assertNotIn("NOTE", out)
        self.assertNotIn("340", out)

    def test_ceil_div(self):
        self.assertEqual((gate.ceil_div(5, 2), gate.ceil_div(4, 2), gate.ceil_div(0, 5)), (3, 2, 0))

    def test_result_text_says_not_approval(self):
        self.assertIn("not approval", cli("gate", "run", "--scenario", "pass")[1])

    def test_gate_is_deterministic(self):
        self.assertEqual(cli("gate", "run", "--scenario", "drift"), cli("gate", "run", "--scenario", "drift"))


class FaultTests(unittest.TestCase):
    def run_fault(self, name: str) -> bool:
        work = Path(tempfile.mkdtemp(prefix="gate_demo_fault_"))
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        with contextlib.redirect_stdout(io.StringIO()):
            return faults.FAULTS[name](work)

    def test_missing_feature_config(self):
        self.assertTrue(self.run_fault("missing_feature_config"))

    def test_wrong_value_type(self):
        self.assertTrue(self.run_fault("wrong_value_type"))

    def test_wrong_branch(self):
        self.assertTrue(self.run_fault("wrong_branch"))

    def test_stale_backup(self):
        self.assertTrue(self.run_fault("stale_backup"))

    def test_filter_omitted(self):
        self.assertTrue(self.run_fault("filter_omitted"))

    def test_pushed_before_code(self):
        self.assertTrue(self.run_fault("pushed_before_code"))

    def test_leftovers_after_restore(self):
        self.assertTrue(self.run_fault("leftovers_after_restore"))

    def test_unknown_fault_is_usage_error(self):
        work = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, work, ignore_errors=True)
        self.assertEqual(cli("--work", work, "faults", "nope")[0], 2)


class RunDemoTests(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.mkdtemp(prefix="gate_demo_cli_")
        self.addCleanup(shutil.rmtree, self.work, ignore_errors=True)

    def test_reset_and_state(self):
        self.assertEqual(cli("--work", self.work, "reset")[0], 0)
        code, out = cli("--work", self.work, "state")
        self.assertEqual(code, 0)
        self.assertIn("prod  profiles 3  features 6", out)

    def test_unknown_subcommand_is_usage_error(self):
        self.assertEqual(cli("--work", self.work, "nonsense")[0], 2)

    def test_no_subcommand_is_usage_error(self):
        self.assertEqual(cli()[0], 2)

    def test_unknown_promotion_scenario(self):
        self.assertEqual(cli("--work", self.work, "promote", "--scenario", "nope")[0], 2)

    def test_walkthrough_completes_with_expected_exit_codes(self):
        code, out = cli("--work", self.work, "walkthrough")
        self.assertEqual(code, 0, out[-500:])
        self.assertIn("WALKTHROUGH COMPLETE", out)
        self.assertNotIn("UNEXPECTED", out)

    def test_walkthrough_is_deterministic(self):
        other = tempfile.mkdtemp(prefix="gate_demo_cli_")
        self.addCleanup(shutil.rmtree, other, ignore_errors=True)
        self.assertEqual(cli("--work", self.work, "walkthrough")[1], cli("--work", other, "walkthrough")[1])

    def test_simulation_label_present(self):
        self.assertIn("SIMULATION", cli("--work", self.work, "reset")[1])

    def test_no_forbidden_identifiers_in_demo_output(self):
        out = cli("--work", self.work, "walkthrough")[1]
        for banned in ("JAC-", "VAP-", "amazonaws", "arn:", "http"):
            self.assertNotIn(banned, out)

    def test_tools_never_touch_the_network_or_cloud_modules(self):
        for path in (DEMO_ROOT / "tools").glob("*.py"):
            text = path.read_text(encoding="utf-8")
            for banned in ("import boto3", "import requests", "import urllib", "import socket"):
                self.assertNotIn(banned, text, path.name)


class ExpectedOutputTests(unittest.TestCase):
    def test_expected_output_is_up_to_date(self):
        text = capture_expected.build()
        self.assertEqual((DEMO_ROOT / "EXPECTED_OUTPUT.md").read_text(encoding="utf-8"), text)


class RealParityTests(unittest.TestCase):
    def test_promote_check_agrees_with_the_real_library_when_available(self):
        path = check_parity.find_real(None)
        if path is None:
            self.skipTest("the real uat_promote.py is not next to the demo")
        rows = check_parity.compare(check_parity.load_real_assess(path))
        self.assertEqual(len(rows), len(seed.SCENARIO_NOTES))
        self.assertTrue(all(r["match"] for r in rows), rows)


if __name__ == "__main__":
    unittest.main()
