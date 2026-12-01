#!/usr/bin/env python3
"""Deterministic checker for a Notion series package (stdlib only).

Usage: python3 -B check_package.py <package_folder> [--strict] [--fix-hints]

Checks: PRIVACY, LINKS, TIMES, STRUCTURE, DEMO, SIMULATION, CASES, PROMPT.
Prints PASS/FAIL/WARN lines (with file:line where applicable). Exit 1 if any
FAIL (with --strict, also on WARN). Matched values are never printed: only the
rule name and the length of the match.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

KIT_DIR = Path(__file__).resolve().parent
DEFAULT_REGISTRY = KIT_DIR / "case_registry.md"

NUM_RE = re.compile(r"^(\d{2})_.+\.md$")
APP_RE = re.compile(r"^A(\d+)_.+\.md$")
FENCE_RE = re.compile(r"^\s*```")

PRIVACY_RULES = [
    ("ticket-id", re.compile(r"(?<![A-Za-z])(?:jac|vap|jcl)-?\d+", re.I)),
    ("uuid", re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I)),
    ("12-digit-number", re.compile(r"(?<!\d)\d{12}(?!\d)")),
    ("amazonaws", re.compile(r"amazonaws", re.I)),
    ("fwd.com", re.compile(r"fwd\.com", re.I)),
    ("url", re.compile(r"https?://[^\s)>\]\"'`]*", re.I)),
    ("arn", re.compile(r"(?<![A-Za-z])arn:", re.I)),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{4,}")),
    ("api-key-sk", re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9]{16,}", re.I)),
    ("hex-24plus", re.compile(r"(?<![0-9A-Za-z])[0-9a-f]{24,}(?![0-9A-Za-z])", re.I)),
    ("users-path", re.compile(r"/Users/", re.I)),
    ("env-name", re.compile(r"vision-(?:dev|uat|prd)", re.I)),
]

HINTS = {
    "ticket-id": "Replace ticket ids with a letter case (Case X) or a neutral phrase.",
    "uuid": "Remove the identifier or replace it with a short invented label.",
    "12-digit-number": "Remove account-like numbers; use an invented short number.",
    "amazonaws": "Remove cloud host names; say 'the cloud service'.",
    "fwd.com": "Remove company host names.",
    "url": "Remove the URL, or add the exact URL to allowlist.txt in the package.",
    "arn": "Remove resource names; say 'a resource'.",
    "aws-access-key": "Remove the key-like string.",
    "api-key-sk": "Remove the key-like string.",
    "hex-24plus": "Shorten or remove the hash/identifier (use 8 characters at most).",
    "users-path": "Replace the home path with a neutral one such as ./project.",
    "env-name": "Use DEV, UAT or PROD instead of profile names.",
    "unresolved-link": "Make [[Title]] equal an H1 of a page in the package.",
    "nav": "Fix the Navigation line: Previous/Next must follow 00, 01..N, A1..Am.",
    "pagecount": "Fix file numbering (contiguous) or the page counts stated in Home.",
    "time-mismatch": "Make the chapter's **Time:** line equal the Home Contents table.",
    "core-path": "Make the page times in the core-path sentence add up to 30.",
    "structure": "Add the missing presenter note / takeaways (3-5 numbered) / Related line.",
    "appendix-note": "Start the appendix with an 'AI reader note' right after Navigation.",
    "fence": "Close or remove the unbalanced ``` fence.",
    "placeholder": "Remove TODO/FIXME/placeholder text (only '<your name>' is allowed).",
    "demo-tests": "Fix the failing demo tests (run them in the demo folder).",
    "demo-expected": "Run tools/capture_expected.py to refresh EXPECTED_OUTPUT.md.",
    "test-count": "Update the stated test count to the real number printed by unittest.",
    "simulation": "Add the word SIMULATION (or ILLUSTRATIVE for economics) near demo output.",
    "case-index": "Add the missing case letter to the Case index table of chapter 08.",
    "case-registry": "Add the case letter to case_registry.md (or fix the letter).",
    "prompt": "Run `python3 -B build_prompt.py` in the package and keep the new PROMPT file.",
}


class Report:
    def __init__(self, hints=False):
        self.hints = hints
        self.fails = 0
        self.warns = 0
        self.passes = 0
        self._check_issue = {}

    def _emit(self, level, check, msg, loc=None, hint=None):
        where = f" {loc}" if loc else ""
        print(f"{level} [{check}]{where} {msg}")
        if self.hints and level != "PASS" and hint in HINTS:
            print(f"      hint: {HINTS[hint]}")

    def fail(self, check, msg, loc=None, hint=None):
        self.fails += 1
        self._check_issue[check] = True
        self._emit("FAIL", check, msg, loc, hint)

    def warn(self, check, msg, loc=None, hint=None):
        self.warns += 1
        self._emit("WARN", check, msg, loc, hint)

    def done(self, check, msg, fails_before):
        if self.fails == fails_before:
            self.passes += 1
            self._emit("PASS", check, msg)


# ----------------------------------------------------------------- helpers

class Page:
    def __init__(self, path, root):
        self.path = path
        self.rel = path.relative_to(root).as_posix()
        self.name = path.name
        self.lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        self.title = None
        for line in self.lines:
            if line.startswith("# "):
                self.title = line[2:].strip()
                break
        self.fenced = set()
        inside = False
        for i, line in enumerate(self.lines):
            if FENCE_RE.match(line):
                inside = not inside
                self.fenced.add(i)
            elif inside:
                self.fenced.add(i)

    def prose(self):
        """Yield (1-based line number, text) outside code fences."""
        for i, line in enumerate(self.lines):
            if i not in self.fenced:
                yield i + 1, line


def collect_pages(pkg):
    nums, apps = [], []
    for p in sorted(pkg.iterdir()):
        if not p.is_file():
            continue
        m = NUM_RE.match(p.name)
        if m:
            nums.append((int(m.group(1)), Page(p, pkg)))
            continue
        m = APP_RE.match(p.name)
        if m:
            apps.append((int(m.group(1)), Page(p, pkg)))
    nums.sort(key=lambda t: t[0])
    apps.sort(key=lambda t: t[0])
    return nums, apps


def strip_code(text):
    return re.sub(r"`[^`]*`", "", text)


def read_allowlist(pkg):
    f = pkg / "allowlist.txt"
    out = []
    if f.is_file():
        for line in f.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                out.append(line)
    return out


# Deliberate fixtures in <name>_demo/tests/: these rules are not applied there.
# ticket-id, aws-access-key and api-key-sk stay strict everywhere.
DEMO_TEST_RELAXED = {"arn", "amazonaws", "users-path", "12-digit-number", "uuid", "hex-24plus", "url"}

# ----------------------------------------------------------------- checks

def check_privacy(pkg, rep):
    before = rep.fails
    allow = read_allowlist(pkg)
    nfiles = 0
    for dirpath, dirnames, filenames in os.walk(pkg):
        dirnames[:] = [d for d in dirnames if d not in ("__pycache__", ".git")]
        for fn in sorted(filenames):
            if fn == "allowlist.txt" or fn.endswith(".pyc"):
                continue
            path = Path(dirpath) / fn
            data = path.read_bytes()
            if b"\0" in data:
                continue
            nfiles += 1
            rel = path.relative_to(pkg)
            in_demo_tests = (
                "tests" in rel.parts[:-1]
                and any(part.endswith("_demo") for part in rel.parts[:-1])
            )
            for n, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
                if in_demo_tests and ("PATTERN" in line or "re.compile" in line):
                    continue
                for name, rx in PRIVACY_RULES:
                    if in_demo_tests and name in DEMO_TEST_RELAXED:
                        continue
                    for m in rx.finditer(line):
                        val = m.group(0)
                        if any(a in val for a in allow):
                            continue
                        rep.fail("PRIVACY", f"rule={name} length={len(val)}",
                                 f"{rel.as_posix()}:{n}", name)
    rep.done("PRIVACY", f"no sensitive pattern in {nfiles} files", before)


def check_links(pkg, rep, nums, apps):
    before = rep.fails
    home = next((p for n, p in nums if n == 0), None)
    if home is None:
        rep.fail("LINKS", "no Home page (00_*.md)", hint="pagecount")
        return
    chapters = [p for n, p in nums if n != 0]
    order = [home] + chapters + [p for _, p in apps]
    titles = {}
    for p in order:
        if p.title is None:
            rep.fail("LINKS", "page has no H1 title", p.rel + ":1", "unresolved-link")
        elif p.title in titles:
            rep.fail("LINKS", "duplicate H1 title", p.rel + ":1", "unresolved-link")
        else:
            titles[p.title] = p
    # page count / contiguity
    nn = [n for n, _ in nums]
    if nn != list(range(len(nn))):
        rep.fail("LINKS", f"numbered files not contiguous from 00 (found {len(nn)} files)",
                 hint="pagecount")
    an = [n for n, _ in apps]
    if an != list(range(1, len(an) + 1)):
        rep.fail("LINKS", f"appendix files not contiguous from A1 (found {len(an)} files)",
                 hint="pagecount")
    for n, line in home.prose():
        m = re.search(r"files\s+01\s+to\s+(\d+),\s*A1\s+to\s+A(\d+)", line)
        if m:
            if int(m.group(1)) != len(chapters) or int(m.group(2)) != len(apps):
                rep.fail("LINKS", f"Home states 01..{m.group(1)}, A1..A{m.group(2)} but package "
                         f"has {len(chapters)} chapters and {len(apps)} appendices",
                         f"{home.rel}:{n}", "pagecount")
    # link resolution
    home_names = {"Home"}
    if home.title:
        home_names.add(home.title)
    for p in order:
        for n, line in p.prose():
            for m in re.finditer(r"\[\[([^\]]+)\]\]", strip_code(line)):
                t = m.group(1).strip()
                if t in titles or t in home_names:
                    continue
                if t == "Page title" and p is home:
                    continue
                rep.fail("LINKS", f"unresolved link target (length {len(t)})",
                         f"{p.rel}:{n}", "unresolved-link")
    # navigation chain
    for i in range(1, len(order)):
        p = order[i]
        navs = [(n, l) for n, l in p.prose() if l.lstrip().startswith("Navigation:")]
        if not navs:
            rep.fail("LINKS", "no Navigation line", p.rel, "nav")
            continue
        exp_prev = {order[i - 1].title or ""}
        if i == 1:
            exp_prev |= home_names
        exp_next = order[i + 1].title if i + 1 < len(order) else None
        for n, l in navs:
            pm = re.search(r"Previous:\s*\[\[([^\]]+)\]\]", l)
            nm = re.search(r"Next:\s*\[\[([^\]]+)\]\]", l)
            if i == 1 and not pm:
                pass  # first chapter may link only to Home
            elif not pm or pm.group(1).strip() not in exp_prev:
                rep.fail("LINKS", "Previous link missing or wrong", f"{p.rel}:{n}", "nav")
            if exp_next is None:
                if nm:
                    rep.fail("LINKS", "Next link on the last page", f"{p.rel}:{n}", "nav")
            elif not nm or nm.group(1).strip() != exp_next:
                rep.fail("LINKS", "Next link missing or wrong", f"{p.rel}:{n}", "nav")
    rep.done("LINKS", f"{len(order)} pages, links and navigation chain consistent", before)


def _home_rows(home):
    rows = {}
    for n, line in home.prose():
        m = re.match(r"^\|\s*(\d+)\s*\|", line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            t = re.search(r"(\d+)\s*min", cells[-1])
            if t:
                rows[int(m.group(1))] = (int(t.group(1)), n)
    return rows


def check_times(pkg, rep, nums, apps):
    before = rep.fails
    home = next((p for n, p in nums if n == 0), None)
    if home is None:
        return
    rows = _home_rows(home)
    if not rows:
        rep.fail("TIMES", "Home 'Contents' table with minutes not found", home.rel, "time-mismatch")
    for n, p in nums:
        if n == 0:
            continue
        tl = None
        for ln, line in p.prose():
            m = re.search(r"\*\*Time:\*\*\D*(\d+)", line)
            if m:
                tl = (int(m.group(1)), ln)
                break
        if n in rows and tl is None:
            rep.warn("TIMES", "chapter has no **Time:** line to compare", p.rel, "structure")
        elif n in rows and tl[0] != rows[n][0]:
            rep.fail("TIMES", f"Home says {rows[n][0]} min, chapter says {tl[0]} min",
                     f"{home.rel}:{rows[n][1]}", "time-mismatch")
    sentence = None
    for n, line in home.prose():
        if line.strip().lower().startswith("core path timing"):
            sentence = (n, line)
            break
    if sentence is None:
        rep.warn("TIMES", "core-path timing sentence not found (cannot verify 30 min)",
                 home.rel, "core-path")
    else:
        n, line = sentence
        head = line.split("That is")[0]
        items = re.findall(r"\((\d+)\s*min\)", head)
        if not items:
            rep.warn("TIMES", "could not parse page times in core-path sentence",
                     f"{home.rel}:{n}", "core-path")
        else:
            total = sum(int(m) for m in items)
            if total != 30:
                rep.fail("TIMES", f"core-path page times add up to {total}, not 30",
                         f"{home.rel}:{n}", "core-path")
            said = re.search(r"That is\s+(\d+)\s+minutes", line)
            if said and int(said.group(1)) != total:
                rep.fail("TIMES", f"sentence says {said.group(1)} but parts add up to {total}",
                         f"{home.rel}:{n}", "core-path")
    rep.done("TIMES", "chapter times match Home; core path adds up", before)


PLACEHOLDER_RE = re.compile(r"\b(TODO|FIXME|TBD|lorem ipsum)\b|XXX", re.I)


def check_structure(pkg, rep, nums, apps):
    before = rep.fails
    for n, p in nums:
        if n == 0:
            continue
        text = p.lines
        if not any(re.search(r"\*\*Time:\*\*", l) for _, l in p.prose()):
            rep.fail("STRUCTURE", "presenter note: **Time:** missing", p.rel, "structure")
        if not any(re.search(r"\*\*Say this:\*\*", l) for _, l in p.prose()):
            rep.fail("STRUCTURE", "presenter note: **Say this:** missing", p.rel, "structure")
        if not any(re.match(r"^\W*Related\b\W*:", l) for _, l in p.prose()):
            rep.fail("STRUCTURE", "no 'Related' line", p.rel, "structure")
        start = None
        for i, l in enumerate(text):
            if i not in p.fenced and re.match(r"^#{2,3}\s+.*takeaway", l, re.I):
                start = i
                break
        if start is None:
            rep.fail("STRUCTURE", "no takeaways section", p.rel, "structure")
        else:
            count = 0
            for l in text[start + 1:]:
                if l.startswith("#") or l.strip() == "---":
                    break
                if re.match(r"^\d+\.\s", l):
                    count += 1
            if not 3 <= count <= 5:
                rep.fail("STRUCTURE", f"takeaways has {count} numbered items (need 3 to 5)",
                         f"{p.rel}:{start + 1}", "structure")
    for _, p in apps:
        first = None
        for n, l in p.prose():
            s = l.strip()
            if not s or l.startswith("#") or s.startswith("Navigation:"):
                continue
            first = (n, s)
            break
        if first is None or "AI reader note" not in first[1]:
            rep.fail("STRUCTURE", "appendix does not start with an 'AI reader note'",
                     f"{p.rel}:{first[0] if first else 1}", "appendix-note")
    for _, p in nums + apps:
        opened = [i for i, l in enumerate(p.lines) if FENCE_RE.match(l)]
        if len(opened) % 2:
            rep.fail("STRUCTURE", "unbalanced ``` fence", f"{p.rel}:{opened[-1] + 1}", "fence")
        for n, l in p.prose():
            if "<your name>" in l or "[[Page title]]" in l:
                continue
            if PLACEHOLDER_RE.search(l):
                rep.fail("STRUCTURE", "TODO/FIXME/placeholder text", f"{p.rel}:{n}", "placeholder")
            elif re.search(r"placeholder text|\[insert [^\]]*\]", strip_code(l), re.I):
                rep.fail("STRUCTURE", "placeholder text", f"{p.rel}:{n}", "placeholder")
    rep.done("STRUCTURE", "presenter notes, takeaways, Related, AI notes, fences OK", before)


def _clean_pycache(root, existing):
    for dirpath, dirnames, _ in os.walk(root):
        for d in list(dirnames):
            full = Path(dirpath) / d
            if d == "__pycache__" and full not in existing:
                shutil.rmtree(full, ignore_errors=True)
                dirnames.remove(d)


def _pycaches(root):
    return {Path(dp) / d for dp, dn, _ in os.walk(root) for d in dn if d == "__pycache__"}


def find_demos(pkg):
    return sorted(d for d in pkg.iterdir() if d.is_dir() and d.name.endswith("_demo"))


def check_demo(pkg, rep, nums, apps):
    demos = find_demos(pkg)
    if not demos:
        return
    before = rep.fails
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    for demo in demos:
        existing = _pycaches(demo)
        actual = None
        try:
            r = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
                               cwd=demo, capture_output=True, text=True, env=env, timeout=600)
            m = re.search(r"Ran (\d+) tests?", r.stderr + r.stdout)
            if r.returncode != 0 or not m:
                rep.fail("DEMO", f"unit tests failed or did not run (exit {r.returncode})",
                         demo.name, "demo-tests")
            if m:
                actual = int(m.group(1))
            cap = demo / "tools" / "capture_expected.py"
            if cap.is_file():
                r2 = subprocess.run([sys.executable, "-B", "tools/capture_expected.py", "--check"],
                                    cwd=demo, capture_output=True, text=True, env=env, timeout=600)
                if r2.returncode != 0:
                    rep.fail("DEMO", f"capture_expected.py --check failed (exit {r2.returncode})",
                             demo.name + "/tools/capture_expected.py", "demo-expected")
        except subprocess.TimeoutExpired:
            rep.fail("DEMO", "demo command timed out", demo.name, "demo-tests")
        finally:
            _clean_pycache(demo, existing)
        if actual is None:
            continue
        files = [p for _, p in nums + apps]
        readme = demo / "README.md"
        if readme.is_file():
            files.append(Page(readme, pkg))
        rx = re.compile(r"\b(\d+)\s+(?:unittest\s+)?tests?\b")
        for p in files:
            for n, line in enumerate(p.lines, 1):
                if not re.search(r"unittest|Ran ", line, re.I):
                    continue
                for m in rx.finditer(line):
                    if int(m.group(1)) != actual:
                        rep.fail("DEMO", f"mentions {m.group(1)} tests, unittest ran {actual}",
                                 f"{p.rel}:{n}", "test-count")
    rep.done("DEMO", "demo tests pass and stated test counts match", before)


def check_simulation(pkg, rep, nums, apps):
    demos = find_demos(pkg)
    if not demos:
        return
    before_w = rep.warns
    names = [d.name for d in demos] + ["run_demo"]
    targets = [p for n, p in nums if n == 9]
    for _, p in apps:
        text = "\n".join(p.lines)
        if any(nm in text for nm in names):
            targets.append(p)
    for p in targets:
        text = "\n".join(p.lines)
        if not re.search(r"SIMULATION|ILLUSTRATIVE", text, re.I):
            rep.warn("SIMULATION", "page shows demo output without SIMULATION/ILLUSTRATIVE label",
                     p.rel, "simulation")
    if rep.warns == before_w:
        print("PASS [SIMULATION] demo pages carry the SIMULATION label")


CASE_HEAD = re.compile(r"\bCases?\s+([A-Z]{1,2})\b(?![a-z])")
CASE_CONT = re.compile(r"^(?:,\s*(?:and\s+)?|\s+(?:and|or)\s+)([A-Z]{1,2})\b(?!\s+[a-z])(?![A-Za-z])")


def _case_letters(line):
    out = []
    for m in CASE_HEAD.finditer(line):
        out.append(m.group(1))
        rest = line[m.end():]
        while True:
            c = CASE_CONT.match(rest)
            if not c:
                break
            out.append(c.group(1))
            rest = rest[c.end():]
    return out


def check_cases(pkg, rep, nums, apps, registry):
    before = rep.fails
    used = {}
    for n, p in nums:
        if not 1 <= n <= 10:
            continue
        for ln, line in p.prose():
            for letter in _case_letters(strip_code(line)):
                used.setdefault(letter, f"{p.rel}:{ln}")
    ch8 = next((p for n, p in nums if n == 8), None)
    index = set()
    if ch8 is None:
        if used:
            rep.fail("CASES", "chapter 08 (case index) is missing", hint="case-index")
        rep.done("CASES", "no cases used", before)
        return
    inside = False
    for n, line in ch8.prose():
        if re.match(r"^#{2,3}\s+Case index", line, re.I):
            inside = True
            continue
        if inside and line.startswith("#"):
            break
        if inside:
            m = re.match(r"^\|\s*(?:Case\s+)?([A-Z]{1,2})\s*\|", line)
            if m:
                index.add(m.group(1))
    if not index and used:
        rep.fail("CASES", "no Case index table found in chapter 08", ch8.rel, "case-index")
    for letter, loc in sorted(used.items()):
        if letter not in index and index:
            rep.fail("CASES", f"Case {letter} used but missing from the Case index", loc, "case-index")
    if registry is not None and registry.is_file():
        reg = set()
        for line in registry.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"^\|\s*(?:Case\s+)?([A-Z]{1,2})\s*\|", line)
            if m:
                reg.add(m.group(1))
            reg.update(re.findall(r"\bCase\s+([A-Z]{1,2})\b", line))
        for letter, loc in sorted(used.items()):
            if letter not in reg:
                rep.warn("CASES", f"Case {letter} has no entry in case_registry.md", loc, "case-registry")
    rep.done("CASES", f"{len(used)} case letters all in the Case index", before)


def check_prompt(pkg, rep):
    script = pkg / "build_prompt.py"
    if not script.is_file():
        return
    before = rep.fails
    prompt = pkg / "PROMPT_build_notion_pages.md"
    if not prompt.is_file():
        rep.fail("PROMPT", "PROMPT_build_notion_pages.md missing", hint="prompt")
        return
    tmp = Path(tempfile.mkdtemp(prefix="pkgcheck_"))
    try:
        copy = tmp / "pkg"
        shutil.copytree(pkg, copy, ignore=shutil.ignore_patterns("__pycache__", ".git"))
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        r = subprocess.run([sys.executable, "-B", "build_prompt.py"], cwd=copy,
                           capture_output=True, text=True, env=env, timeout=300)
        if r.returncode != 0:
            first = (r.stderr or r.stdout).strip().splitlines()[:1]
            rep.fail("PROMPT", f"build_prompt.py failed (exit {r.returncode}): "
                     f"{first[0][:100] if first else ''}", "build_prompt.py", "prompt")
        elif (copy / prompt.name).read_bytes() != prompt.read_bytes():
            rep.fail("PROMPT", "PROMPT_build_notion_pages.md is out of date", prompt.name, "prompt")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    rep.done("PROMPT", "PROMPT file is up to date", before)


# ----------------------------------------------------------------- main

def run(pkg, strict=False, hints=False, registry=DEFAULT_REGISTRY):
    pkg = Path(pkg).resolve()
    rep = Report(hints)
    if not pkg.is_dir():
        print(f"FAIL [ARGS] not a folder: {pkg.name}")
        return 1
    existing = _pycaches(pkg)
    for pc in sorted(existing):
        rep.warn("PYCACHE", "generated __pycache__ folder present; delete it", pc.relative_to(pkg).as_posix())
    nums, apps = collect_pages(pkg)
    check_privacy(pkg, rep)
    check_links(pkg, rep, nums, apps)
    check_times(pkg, rep, nums, apps)
    check_structure(pkg, rep, nums, apps)
    check_demo(pkg, rep, nums, apps)
    check_simulation(pkg, rep, nums, apps)
    check_cases(pkg, rep, nums, apps, registry)
    check_prompt(pkg, rep)
    _clean_pycache(pkg, existing)
    print(f"SUMMARY {pkg.name}: {rep.fails} FAIL, {rep.warns} WARN, {rep.passes} checks passed")
    return 1 if rep.fails or (strict and rep.warns) else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("package")
    ap.add_argument("--strict", action="store_true", help="treat WARN as FAIL")
    ap.add_argument("--fix-hints", action="store_true", help="print suggested fixes")
    ap.add_argument("--registry", default=str(DEFAULT_REGISTRY), help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    return run(a.package, a.strict, a.fix_hints, Path(a.registry))


if __name__ == "__main__":
    sys.exit(main())
