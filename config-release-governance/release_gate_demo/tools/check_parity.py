#!/usr/bin/env python3
"""Optional parity check: does promote_check.py give the same verdict as the REAL library? (SIMULATION histories)

For every named promotion history of the demo this tool
  1. runs the demo's `assess` (promote_check.py),
  2. builds the same history as a REAL git repository in a temporary folder (empty trees, one commit
     per simulated commit, ticket letters turned into digits, e.g. TKT-A -> TKT-1),
  3. loads the real ocr_eval_projects/uat_promote.py directly from its file (the package is not
     imported, nothing else is executed) and runs its `assess(..., fetch=False)`,
  4. compares verdict, number of commits only on the target, the promoted subjects and the number
     of 'other ticket' commits.
No network: the real function is called with fetch=False and only reads the temporary repository.
The real file is found by walking up from this folder (ocr_eval_projects/src/ocr_eval_projects/uat_promote.py)
or by --real-src. If it or git is missing, the tool says SKIPPED and exits 3.
It does NOT compare the advice text, the content-difference line (the demo trees are not real
files) or the description. The parity of the CLI (exit codes) is covered by the demo tests.

Exit codes: 0 all scenarios agree, 1 a mismatch, 3 skipped (real code or git not found).
"""

from __future__ import annotations

import argparse
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from common import DEMO_ROOT, EXIT_FAIL, EXIT_OK, EXIT_UNDECIDED
from gitsim import Repo
from promote_check import assess as demo_assess
from seed import SCENARIO_NOTES, SCENARIO_TICKETS, scenario_repo

REAL_REL = Path("ocr_eval_projects") / "src" / "ocr_eval_projects" / "uat_promote.py"


def to_real_subject(subject: str) -> str:
    return re.sub(r"TKT-([A-Z])", lambda m: f"TKT-{ord(m.group(1)) - 64}", subject)


def find_real(explicit: str | None) -> Path | None:
    candidates = [Path(explicit) / "ocr_eval_projects" / "uat_promote.py"] if explicit else []
    candidates += [parent / REAL_REL for parent in DEMO_ROOT.parents]
    return next((c for c in candidates if c.is_file()), None)


def load_real_assess(path: Path):
    spec = importlib.util.spec_from_file_location("real_uat_promote", path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module.assess


def _git(repo: Path, *args: str, stdin: str | None = None, date: str = "2000-01-01T00:00:00Z") -> str:
    env = dict(os.environ, GIT_AUTHOR_NAME="demo", GIT_AUTHOR_EMAIL="demo.invalid",
               GIT_COMMITTER_NAME="demo", GIT_COMMITTER_EMAIL="demo.invalid",
               GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date,
               GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
    return subprocess.run(["git", "-C", str(repo), *args], input=stdin, capture_output=True, text=True,
                          check=True, env=env).stdout.strip()


def build_real_repo(sim: Repo, path: Path) -> None:
    _git(path.parent, "init", "-q", str(path))
    tree = _git(path, "mktree", stdin="")
    real: dict[str, str] = {}
    for branch in sorted(sim.branches):
        parent = None
        for cid in sim.branches[branch]:
            if cid not in real:
                args = ["commit-tree", tree, "-m", to_real_subject(sim.commits[cid]["subject"])]
                if parent:
                    args[2:2] = ["-p", parent]
                # a rebased copy gets a new committer date, like a real rebase: same message, new hash
                date = "2000-01-02T00:00:00Z" if sim.commits[cid].get("copy_of") else "2000-01-01T00:00:00Z"
                real[cid] = _git(path, *args, date=date)
            parent = real[cid]
        if parent:
            _git(path, "update-ref", f"refs/heads/{branch}", parent)


def compare(real_assess) -> list[dict[str, Any]]:
    rows = []
    root = Path(tempfile.mkdtemp(prefix="gate_demo_parity_"))
    try:
        for name in SCENARIO_NOTES:
            sim = scenario_repo(name)
            tickets = [t for t in SCENARIO_TICKETS[name].split(",") if t]
            mine = demo_assess(sim, "develop", "uat", tickets)
            repo_path = root / name
            build_real_repo(sim, repo_path)
            real = real_assess(repo_path, "develop", "uat", [to_real_subject(t) for t in tickets], fetch=False)
            same = (
                mine["verdict"] == real["verdict"]
                and mine["target_only_count"] == real["target_only_count"]
                and [to_real_subject(c["subject"]) for c in mine["promoted"]] == [c["subject"] for c in real["promoted"]]
                and len(mine["unexpected"]) == len(real["unexpected"])
            )
            rows.append({"scenario": name, "demo": mine["verdict"], "real": real["verdict"],
                         "target_only": f"{mine['target_only_count']}/{real['target_only_count']}",
                         "promoted": f"{len(mine['promoted'])}/{len(real['promoted'])}",
                         "unexpected": f"{len(mine['unexpected'])}/{len(real['unexpected'])}", "match": same})
    finally:
        shutil.rmtree(root, ignore_errors=True)
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 all agree, 1 mismatch, 3 skipped.")
    parser.add_argument("--real-src", default=None,
                        help="folder that contains ocr_eval_projects/uat_promote.py (default: found by walking up)")
    args = parser.parse_args(argv)
    path = find_real(args.real_src)
    if path is None or shutil.which("git") is None:
        print("SKIPPED: the real uat_promote.py or git was not found; no parity claim is made.")
        return EXIT_UNDECIDED
    rows = compare(load_real_assess(path))
    print("PARITY of promote_check.py with the real uat_promote.assess (histories are SIMULATION; the real code ran on a temporary git repo, no network)")
    print(f"{'scenario':<22} {'demo':<8} {'real':<8} {'target-only':<12} {'promoted':<9} {'other-ticket':<13} match")
    for r in rows:
        print(f"{r['scenario']:<22} {r['demo']:<8} {r['real']:<8} {r['target_only']:<12} {r['promoted']:<9} "
              f"{r['unexpected']:<13} {'yes' if r['match'] else 'NO'}")
    ok = all(r["match"] for r in rows)
    print("RESULT: " + ("all scenarios agree (count columns read demo/real)" if ok else "MISMATCH"))
    return EXIT_OK if ok else EXIT_FAIL


if __name__ == "__main__":
    raise SystemExit(main())
