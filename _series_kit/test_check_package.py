import contextlib
import io
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import check_package as cp  # noqa: E402

TIMES = {1: 3, 2: 4, 3: 6, 4: 6, 5: 6, 6: 5, 7: 3, 8: 5}
CHAPTER_TITLES = {n: f"{n}. Chapter {n}" for n in TIMES}
APP_TITLES = {1: "Appendix A: One", 2: "Appendix B: Two"}


def order_titles():
    return ["Home"] + [CHAPTER_TITLES[n] for n in sorted(TIMES)] + [APP_TITLES[n] for n in sorted(APP_TITLES)]


def nav(i, titles):
    prev = f"Previous: [[{titles[i - 1]}]] | " if i > 0 else ""
    nxt = f" | Next: [[{titles[i + 1]}]]" if i + 1 < len(titles) else ""
    return f"Navigation: {prev}[[Home]]{nxt}"


def make_pkg(root, demo=False, build_prompt=False):
    root = Path(root)
    titles = order_titles()
    rows = "\n".join(f"| {n} | [[{CHAPTER_TITLES[n]}]] | x | {TIMES[n]} min |" for n in sorted(TIMES))
    (root / "00_Home.md").write_text(
        "# Home\n\n> Paste this page. Replace each \"[[Page title]]\" with a mention.\n\n"
        "**Owner:** <your name>\n\nUse files 01 to 08, A1 to A2.\n\n## Contents\n\n"
        "| # | Page | What | Time |\n|---|---|---|---|\n" + rows + "\n\n"
        "Core path timing: page 1 (3 min), page 2 (4 min), page 3 (6 min), page 4 (6 min), "
        "page 5 (6 min), page 6 (5 min). That is 30 minutes.\n", encoding="utf-8")
    for n in sorted(TIMES):
        i = n
        body = f"# {CHAPTER_TITLES[n]}\n\n{nav(i, titles)}\n\n**Time:** {TIMES[n]} minutes.\n" \
               "**Say this:** \"Short.\"\n\n## Body\n\nText about Case A here.\n\n" \
               "## Key takeaways\n\n1. One.\n2. Two.\n3. Three.\n\n---\n\n" \
               f"Related: [[{CHAPTER_TITLES[1]}]]\n\n{nav(i, titles)}\n"
        if n == 8:
            body = body.replace("## Body\n", "## Case index\n\n| Case | Story |\n|---|---|\n"
                                "| A | story |\n| B | story |\n")
        (root / f"{n:02d}_Chapter_{n}.md").write_text(body, encoding="utf-8")
    for a in sorted(APP_TITLES):
        i = 8 + a
        (root / f"A{a}_App_{a}.md").write_text(
            f"# {APP_TITLES[a]}\n\n{nav(i, titles)}\n\n> AI reader note: use this.\n\nText.\n",
            encoding="utf-8")
    if demo:
        d = root / "mini_demo"
        (d / "tests").mkdir(parents=True)
        (d / "tests" / "test_x.py").write_text(
            "import unittest\n\nclass T(unittest.TestCase):\n    def test_a(self):\n        pass\n"
            "    def test_b(self):\n        pass\n", encoding="utf-8")
        (d / "README.md").write_text("# Demo\n\nThe demo has 2 unittest tests.\n", encoding="utf-8")
    if build_prompt:
        (root / "build_prompt.py").write_text(
            "from pathlib import Path\nd = Path(__file__).resolve().parent\n"
            "out = ''.join(p.read_text() for p in sorted(d.glob('[0-9][0-9]_*.md')))\n"
            "(d / 'PROMPT_build_notion_pages.md').write_text(out)\n", encoding="utf-8")
        run_script(root)


def run_script(root):
    subprocess.run([sys.executable, "-B", "build_prompt.py"], cwd=root, check=True)


def run_check(pkg, *flags, registry=None):
    argv = [str(pkg), *flags]
    argv += ["--registry", str(registry or (Path(pkg).parent / "no_registry.md"))]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = cp.main(argv)
    return code, buf.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.pkg = self.tmp / "pkg"
        self.pkg.mkdir()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def edit(self, name, old, new):
        p = self.pkg / name
        t = p.read_text(encoding="utf-8")
        self.assertIn(old, t)
        p.write_text(t.replace(old, new, 1), encoding="utf-8")

    def lines(self, out, level, check):
        return [l for l in out.splitlines() if l.startswith(f"{level} [{check}]")]


class TestPass(Base):
    def test_clean_package_passes(self):
        make_pkg(self.pkg)
        code, out = run_check(self.pkg)
        self.assertEqual(code, 0, out)
        for c in ("PRIVACY", "LINKS", "TIMES", "STRUCTURE", "CASES"):
            self.assertTrue(self.lines(out, "PASS", c), c)


class TestPrivacy(Base):
    def test_fails_without_echoing_value(self):
        make_pkg(self.pkg)
        secret = "jac" + "3254"
        self.edit("03_Chapter_3.md", "Text about", f"See {secret} and Text about")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        self.assertTrue(any("ticket-id" in l and "03_Chapter_3.md:" in l for l in self.lines(out, "FAIL", "PRIVACY")))
        self.assertNotIn(secret, out)

    def test_each_rule_detected(self):
        make_pkg(self.pkg)
        samples = ["-".join(["12345678", "1234", "1234", "1234", "123456789012"]),
                   "bucket.s3." + "amazonaws" + ".com", "a" * 3 + "b" * 21 + "c" * 4 + "0",
                   "arn" + ":aws", "AKIA" + "ABCDEFGH", "sk" + "-" + "a1" * 10,
                   "/Us" + "ers/me", "vision" + "-uat", "123456789" + "012"]
        (self.pkg / "A1_App_1.md").write_text(
            (self.pkg / "A1_App_1.md").read_text() + "\n" + "\n".join(samples) + "\n", encoding="utf-8")
        code, out = run_check(self.pkg)
        got = " ".join(self.lines(out, "FAIL", "PRIVACY"))
        for rule in ("uuid", "amazonaws", "hex-24plus", "arn", "aws-access-key", "api-key-sk",
                     "users-path", "env-name", "12-digit-number"):
            self.assertIn(f"rule={rule}", got)

    def test_url_allowlist(self):
        make_pkg(self.pkg)
        self.edit("02_Chapter_2.md", "Text about", "Visit https://example.org/doc and Text about")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        (self.pkg / "allowlist.txt").write_text("# ok\nhttps://example.org/doc\n", encoding="utf-8")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 0, out)

    def test_demo_tests_pattern_lines_skipped(self):
        make_pkg(self.pkg, demo=True)
        t = self.pkg / "mini_demo" / "tests" / "test_p.py"
        t.write_text('import re\nPATTERN = re.compile(r"jac\\d+")\nx = "jac' + '123"\n', encoding="utf-8")
        code, out = run_check(self.pkg)
        fails = self.lines(out, "FAIL", "PRIVACY")
        self.assertEqual(len(fails), 1)
        self.assertIn("test_p.py:3", fails[0])


class TestLinks(Base):
    def test_unresolved_link(self):
        make_pkg(self.pkg)
        self.edit("04_Chapter_4.md", "Text about", "Go to [[Nope]] and Text about")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        self.assertTrue(any("04_Chapter_4.md:" in l for l in self.lines(out, "FAIL", "LINKS")))

    def test_broken_navigation(self):
        make_pkg(self.pkg)
        self.edit("05_Chapter_5.md", "Next: [[6. Chapter 6]]", "Next: [[7. Chapter 7]]")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        self.assertTrue(any("Next link" in l for l in self.lines(out, "FAIL", "LINKS")))

    def test_missing_navigation_and_page_count(self):
        make_pkg(self.pkg)
        (self.pkg / "03_Chapter_3.md").unlink()
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        self.assertTrue(any("not contiguous" in l for l in self.lines(out, "FAIL", "LINKS")))


class TestTimes(Base):
    def test_chapter_time_mismatch(self):
        make_pkg(self.pkg)
        self.edit("03_Chapter_3.md", "**Time:** 6 minutes", "**Time:** 7 minutes")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        self.assertTrue(any("Home says 6" in l for l in self.lines(out, "FAIL", "TIMES")))

    def test_core_path_sum_wrong_and_unparsable(self):
        make_pkg(self.pkg)
        self.edit("00_Home.md", "page 6 (5 min)", "page 6 (7 min)")
        code, out = run_check(self.pkg)
        self.assertTrue(any("not 30" in l for l in self.lines(out, "FAIL", "TIMES")))
        make_pkg(self.pkg)
        self.edit("00_Home.md", "Core path timing", "Core route")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 0)
        self.assertTrue(self.lines(out, "WARN", "TIMES"))
        code, out = run_check(self.pkg, "--strict")
        self.assertEqual(code, 1)


class TestStructure(Base):
    def test_takeaway_count(self):
        make_pkg(self.pkg)
        self.edit("02_Chapter_2.md", "3. Three.\n", "3. Three.\n4. a\n5. b\n6. c\n")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        self.assertTrue(any("6 numbered" in l for l in self.lines(out, "FAIL", "STRUCTURE")))

    def test_missing_related_and_say_this(self):
        make_pkg(self.pkg)
        self.edit("02_Chapter_2.md", "Related: [[1. Chapter 1]]", "See also")
        self.edit("03_Chapter_3.md", "**Say this:**", "**Say:**")
        code, out = run_check(self.pkg)
        msgs = " ".join(self.lines(out, "FAIL", "STRUCTURE"))
        self.assertIn("Related", msgs)
        self.assertIn("Say this", msgs)

    def test_appendix_note_fence_and_todo(self):
        make_pkg(self.pkg)
        self.edit("A1_App_1.md", "> AI reader note: use this.", "Plain intro.")
        self.edit("06_Chapter_6.md", "Text about", "```mermaid\nflowchart TD\nText about")
        self.edit("07_Chapter_7.md", "Text about", "TODO fix. Text about")
        code, out = run_check(self.pkg)
        msgs = " ".join(self.lines(out, "FAIL", "STRUCTURE"))
        self.assertIn("AI reader note", msgs)
        self.assertIn("unbalanced", msgs)
        self.assertIn("TODO", msgs)

    def test_allowed_placeholders(self):
        make_pkg(self.pkg)
        code, out = run_check(self.pkg)
        self.assertEqual(code, 0, out)


class TestDemo(Base):
    def test_demo_pass_and_count_mismatch_and_no_pycache(self):
        make_pkg(self.pkg, demo=True)
        (self.pkg / "08_Chapter_8.md").write_text(
            (self.pkg / "08_Chapter_8.md").read_text() + "\nSIMULATION.\n", encoding="utf-8")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 0, out)
        self.assertTrue(self.lines(out, "PASS", "DEMO"))
        self.edit("mini_demo/README.md", "2 unittest tests", "5 unittest tests")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        self.assertTrue(any("mentions 5 tests" in l for l in self.lines(out, "FAIL", "DEMO")))
        self.assertEqual(list(self.pkg.rglob("__pycache__")), [])

    def test_demo_failing_tests(self):
        make_pkg(self.pkg, demo=True)
        (self.pkg / "mini_demo" / "tests" / "test_bad.py").write_text(
            "import unittest\n\nclass B(unittest.TestCase):\n    def test_x(self):\n        self.fail('x')\n",
            encoding="utf-8")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        self.assertTrue(any("unit tests failed" in l for l in self.lines(out, "FAIL", "DEMO")))


class TestSimulation(Base):
    def test_warn_when_label_missing_then_pass(self):
        make_pkg(self.pkg, demo=True)
        (self.pkg / "09_Chapter_9.md").write_text("# 9. Chapter 9\n\nOutput of mini_demo.\n", encoding="utf-8")
        code, out = run_check(self.pkg)
        self.assertTrue(self.lines(out, "WARN", "SIMULATION"))
        (self.pkg / "09_Chapter_9.md").write_text("# 9. Chapter 9\n\nSIMULATION output.\n", encoding="utf-8")
        code, out = run_check(self.pkg)
        self.assertFalse(self.lines(out, "WARN", "SIMULATION"))


class TestCases(Base):
    def test_missing_from_index(self):
        make_pkg(self.pkg)
        self.edit("02_Chapter_2.md", "Text about Case A", "Text about Case Z and Cases A, B")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        fails = self.lines(out, "FAIL", "CASES")
        self.assertEqual(len(fails), 1)
        self.assertIn("Case Z", fails[0])

    def test_registry_warns_and_missing_registry_skipped(self):
        make_pkg(self.pkg)
        reg = self.tmp / "case_registry.md"
        reg.write_text("| Case | Story |\n|---|---|\n| B | x |\n", encoding="utf-8")
        code, out = run_check(self.pkg, registry=reg)
        self.assertEqual(code, 0)
        self.assertTrue(any("Case A" in l for l in self.lines(out, "WARN", "CASES")))
        code, out = run_check(self.pkg)
        self.assertFalse(self.lines(out, "WARN", "CASES"))


class TestPrompt(Base):
    def test_up_to_date_then_stale(self):
        make_pkg(self.pkg, build_prompt=True)
        code, out = run_check(self.pkg)
        self.assertEqual(code, 0, out)
        self.assertTrue(self.lines(out, "PASS", "PROMPT"))
        self.edit("02_Chapter_2.md", "Text about", "More words. Text about")
        code, out = run_check(self.pkg)
        self.assertEqual(code, 1)
        self.assertTrue(any("out of date" in l for l in self.lines(out, "FAIL", "PROMPT")))


class TestFlags(Base):
    def test_fix_hints(self):
        make_pkg(self.pkg)
        self.edit("02_Chapter_2.md", "Text about", "Go [[Nope]]. Text about")
        _, plain = run_check(self.pkg)
        _, hinted = run_check(self.pkg, "--fix-hints")
        self.assertNotIn("hint:", plain)
        self.assertIn("hint:", hinted)

    def test_cli_exit_code(self):
        make_pkg(self.pkg)
        r = subprocess.run([sys.executable, "-B", str(HERE / "check_package.py"), str(self.pkg)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)
        self.edit("02_Chapter_2.md", "Text about", "[[Nope]] Text about")
        r = subprocess.run([sys.executable, "-B", str(HERE / "check_package.py"), str(self.pkg)],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)


class TestDemoTestFixtures(Base):
    def _fixture(self, lines):
        make_pkg(self.pkg, demo=True)
        f = self.pkg / "mini_demo" / "tests" / "test_x.py"
        f.write_text(f.read_text() + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
        return run_check(self.pkg)

    def test_relaxed_rules_in_demo_tests(self):
        code, out = self._fixture(["# " + "arn" + ":aws", "# /Us" + "ers/me", "# " + "bucket.amazon" + "aws.com",
                                   "# " + "123456789" + "012", "# https://example.org/x"])
        self.assertEqual(self.lines(out, "FAIL", "PRIVACY"), [], out)

    def test_strict_rules_in_demo_tests(self):
        code, out = self._fixture(["# " + "jac" + "3254", "# AKIA" + "ABCDEFGH", "# sk" + "-" + "a1" * 10])
        self.assertEqual(len(self.lines(out, "FAIL", "PRIVACY")), 3, out)

    def test_relaxed_rules_still_flagged_elsewhere(self):
        make_pkg(self.pkg, demo=True)
        f = self.pkg / "mini_demo" / "README.md"
        f.write_text(f.read_text() + "\n/Us" + "ers/me\n", encoding="utf-8")
        _, out = run_check(self.pkg)
        self.assertTrue(self.lines(out, "FAIL", "PRIVACY"))


class TestTimeAndPycache(Base):
    def test_time_with_about(self):
        make_pkg(self.pkg)
        self.edit("02_Chapter_2.md", "**Time:** 4 minutes.", "**Time:** about 4 minutes.")
        _, out = run_check(self.pkg)
        self.assertEqual(self.lines(out, "FAIL", "TIMES"), [], out)

    def test_pycache_warns(self):
        make_pkg(self.pkg)
        (self.pkg / "__pycache__").mkdir()
        code, out = run_check(self.pkg)
        self.assertEqual(code, 0)
        self.assertTrue(self.lines(out, "WARN", "PYCACHE"), out)

    def test_no_case_letters_passes(self):
        make_pkg(self.pkg)
        for p in self.pkg.glob("0*_Chapter_*.md"):
            p.write_text(p.read_text().replace("Case A", "the case").replace("| A | story |\n| B | story |\n", ""))
        _, out = run_check(self.pkg)
        self.assertEqual(self.lines(out, "FAIL", "CASES"), [], out)


if __name__ == "__main__":
    unittest.main()
