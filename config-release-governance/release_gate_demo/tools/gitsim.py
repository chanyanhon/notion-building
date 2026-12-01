"""Tiny git simulation (SIMULATION): branches are lists of commits, trees are file maps.

Enough to reproduce what the promotion check sees:
- a branch is an ordered list of commit ids (oldest first); two branches share a commit only
  when they hold the SAME id (the same hash);
- a rebased copy has the same subject and content but a NEW id (it has a different parent),
  so it counts as a different commit: this is how a rebase-style merge makes uat 'ahead';
- a merge without fast-forward adds one merge commit to the target that the source lacks.

Ticket tags in subjects look like TKT-A. DEMO CHOICE: the real check looks for keys with
digits (for example ABC-123); the demo uses letters so that no real ticket id appears.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

from common import DemoError, EXIT_FAIL, EXIT_OK, EXIT_USAGE, canonical_json, read_json, work_dir, write_json

TICKET_RE = re.compile(r"\bTKT-[A-Z]\b")


class Repo:
    def __init__(self, data: dict[str, Any] | None = None):
        self.data = data or {"commits": {}, "branches": {}, "checkout": {"branch": None, "dirty": {}}}

    # persistence
    @classmethod
    def load(cls, path: Path) -> "Repo":
        return cls(read_json(path))

    def save(self, path: Path) -> None:
        write_json(path, self.data)

    @property
    def commits(self) -> dict[str, dict[str, Any]]:
        return self.data["commits"]

    @property
    def branches(self) -> dict[str, list[str]]:
        return self.data["branches"]

    # history
    def tip(self, branch: str) -> str | None:
        self._need(branch)
        ids = self.branches[branch]
        return ids[-1] if ids else None

    def _need(self, branch: str) -> None:
        if branch not in self.branches:
            raise DemoError(f"unknown branch '{branch}'")

    @staticmethod
    def _make_id(subject: str, parents: list[str], files: dict, copy_of: str | None = None) -> str:
        # copy_of stands for the new committer date a real rebase writes: a copy never shares the hash.
        blob = json.dumps([subject, parents, files, copy_of], sort_keys=True)
        return hashlib.sha1(blob.encode("utf-8")).hexdigest()[:7]

    def commit(self, branch: str, subject: str, files: dict[str, Any] | None = None,
               copy_of: str | None = None, extra_parent: str | None = None) -> str:
        """Add a commit on top of a branch. files: path -> content (dict) or None (delete)."""
        self._need(branch)
        files = files or {}
        parents = [p for p in (self.tip(branch), extra_parent) if p]
        cid = self._make_id(subject, parents, files, copy_of)
        self.commits[cid] = {"subject": subject, "parents": parents, "files": files, "copy_of": copy_of}
        self.branches[branch].append(cid)
        return cid

    def new_branch(self, name: str, from_branch: str) -> None:
        self._need(from_branch)
        self.branches[name] = list(self.branches[from_branch])

    def rebased_copy(self, cid: str, onto_branch: str) -> str:
        """Same subject and content, new id: what a rewriting merge style leaves behind."""
        c = self.commits[cid]
        return self.commit(onto_branch, c["subject"], c["files"], copy_of=cid)

    def fast_forward(self, target: str, source: str) -> None:
        self._need(target)
        self._need(source)
        t, s = self.branches[target], self.branches[source]
        if s[: len(t)] != t:
            raise DemoError(f"cannot fast-forward '{target}' to '{source}': '{target}' has commits '{source}' lacks")
        self.branches[target] = list(s)

    def merge(self, target: str, source: str, no_ff: bool = False) -> str | None:
        """Merge source into target. Fast-forwards when possible (unless no_ff); returns the merge commit id."""
        self._need(target)
        self._need(source)
        t, s = self.branches[target], self.branches[source]
        if not no_ff and s[: len(t)] == t:
            self.branches[target] = list(s)
            return None
        missing = [c for c in s if c not in set(t)]
        t.extend(missing)
        return self.commit(target, f"Merge {source} into {target}", {}, extra_parent=self.tip(source))

    def only_on(self, a: str, b: str) -> list[str]:
        """Commit ids on branch a that branch b lacks, newest first (like git log b..a)."""
        self._need(a)
        self._need(b)
        have = set(self.branches[b])
        return [c for c in reversed(self.branches[a]) if c not in have]

    def log(self, branch: str) -> list[dict[str, Any]]:
        self._need(branch)
        return [{"sha": c, "subject": self.commits[c]["subject"]} for c in reversed(self.branches[branch])]

    # trees
    def tree(self, branch: str) -> dict[str, Any]:
        self._need(branch)
        files: dict[str, Any] = {}
        for cid in self.branches[branch]:
            for path, content in self.commits[cid]["files"].items():
                if content is None:
                    files.pop(path, None)
                else:
                    files[path] = content
        return files

    def checkout(self, branch: str) -> None:
        self._need(branch)
        self.data["checkout"] = {"branch": branch, "dirty": {}}

    @property
    def checkout_branch(self) -> str | None:
        return self.data["checkout"]["branch"]

    @property
    def dirty(self) -> dict[str, Any]:
        return self.data["checkout"]["dirty"]

    def edit_file(self, path: str, content: dict | None) -> None:
        """An uncommitted edit in the checkout (None = file removed)."""
        self.data["checkout"]["dirty"][path] = content

    def working_tree(self) -> dict[str, Any]:
        branch = self.checkout_branch
        if branch is None:
            raise DemoError("no checkout")
        files = self.tree(branch)
        for path, content in self.dirty.items():
            if content is None:
                files.pop(path, None)
            else:
                files[path] = content
        return files


def tickets_in(subject: str) -> list[str]:
    return TICKET_RE.findall(subject)


def tree_diff_count(a: dict[str, Any], b: dict[str, Any]) -> int:
    paths = set(a) | set(b)
    return sum(1 for p in paths if canonical_json(a.get(p)) != canonical_json(b.get(p)))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Tiny git simulation (SIMULATION). Exit codes: 0 ok, 1 refused, 2 bad usage.")
    parser.add_argument("--work", default=None, help="work folder (default: ./work)")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("log").add_argument("branch", nargs="?")
    sub.add_parser("state")
    p = sub.add_parser("checkout")
    p.add_argument("branch")
    p = sub.add_parser("ff", help="fast-forward TARGET to SOURCE (a pull request completed with Rebase and fast-forward)")
    p.add_argument("target")
    p.add_argument("source")
    p = sub.add_parser("merge", help="merge SOURCE into TARGET; --no-ff always adds a merge commit")
    p.add_argument("target")
    p.add_argument("source")
    p.add_argument("--no-ff", action="store_true")
    p = sub.add_parser("edit", help="make an uncommitted edit to a profile payload key in the checkout")
    p.add_argument("profile_id")
    p.add_argument("key")
    p.add_argument("value")
    args = parser.parse_args(argv)

    work = work_dir(args.work)
    path = work / "repo.json"
    try:
        repo = Repo.load(path)
        if args.command == "log":
            for branch in ([args.branch] if args.branch else ["main", "uat", "develop"]):
                print(f"{branch}:")
                for row in repo.log(branch):
                    print(f"  {row['sha']} {row['subject']}")
            return EXIT_OK
        if args.command == "state":
            for branch in sorted(repo.branches):
                print(f"{branch:<14} tip {repo.tip(branch)}  commits {len(repo.branches[branch])}")
            print(f"checkout: {repo.checkout_branch}; uncommitted edits: {len(repo.dirty)}")
            return EXIT_OK
        if args.command == "checkout":
            repo.checkout(args.branch)
            print(f"checked out {args.branch} (clean)")
        elif args.command == "ff":
            repo.fast_forward(args.target, args.source)
            print(f"{args.target} fast-forwarded to {repo.tip(args.target)} ({args.source})")
        elif args.command == "merge":
            mid = repo.merge(args.target, args.source, no_ff=args.no_ff)
            print(f"{args.target} now at {repo.tip(args.target)}" + (f" (merge commit {mid})" if mid else " (fast-forward)"))
        elif args.command == "edit":
            tree = repo.working_tree()
            file = f"bundled_profiles/{args.profile_id}.json"
            if file not in tree:
                raise DemoError(f"no such profile file: {file}")
            payload = dict(tree[file])
            payload[args.key] = args.value
            repo.edit_file(file, payload)
            print(f"uncommitted edit in the checkout: {file} key {args.key}")
        repo.save(path)
        return EXIT_OK
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_FAIL if "fast-forward" in str(exc) else EXIT_USAGE


if __name__ == "__main__":
    raise SystemExit(main())
