#!/usr/bin/env python3
"""Docs check: pages under docs/ must be fresh and must point at real paths.

Every Markdown page needs front matter with a last_reviewed date (YYYY-MM-DD)
no older than --max-age-days (default 30). Backticked path references
(`folder/file.ext`, anything with a '/') must exist relative to the workspace.
Fenced code blocks are ignored. A stale or dead page is worse than no page:
readers trust it.

Exit codes: 0 PASS, 1 FAIL, 2 bad usage.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (add_today_arg, add_workspace_arg, date_or_none, finish,  # noqa: E402
                    require_workspace, resolve_today, run_main)

FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
FENCE = re.compile(r"^```.*?^```", re.DOTALL | re.MULTILINE)
BACKTICK = re.compile(r"`([^`\n]+)`")
NOT_A_PATH_CHARS = set(" <>*{}$()|:;,=!?\"'")


def parse_front_matter(text: str) -> tuple[dict[str, str] | None, str]:
    """Return (key/value dict or None, body without the front matter)."""
    match = FRONT_MATTER.match(text)
    if not match:
        return None, text
    fields = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, _, value = line.partition(":")
            fields[key.strip()] = value.strip()
    return fields, text[match.end():]


def path_references(body: str) -> list[tuple[int, str]]:
    """(line number in body, token) for each backticked token that looks like a path."""
    body = FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), body)
    found = []
    for lineno, line in enumerate(body.splitlines(), start=1):
        for token in BACKTICK.findall(line):
            if "/" in token and not (set(token) & NOT_A_PATH_CHARS) and not token.startswith(("/", "~")):
                found.append((lineno, token))
    return found


def check(workspace: Path, today, max_age_days: int = 30) -> list[str]:
    """Return [DOCS] problem lines for every page under docs/."""
    docs_dir = workspace / "docs"
    if not docs_dir.is_dir():
        return ["[DOCS] docs: rule=docs-exist: docs/ folder is missing. Fix: create it with an index page."]
    problems: list[str] = []
    for page in sorted(docs_dir.rglob("*.md")):
        rel = page.relative_to(workspace).as_posix()
        text = page.read_text(encoding="utf-8")
        fields, body = parse_front_matter(text)
        offset = text[:len(text) - len(body)].count("\n")
        if fields is None or "last_reviewed" not in fields:
            problems.append(f"[DOCS] {rel}: rule=front-matter: no last_reviewed in front matter. "
                            f"Fix: add a block starting with --- containing last_reviewed: YYYY-MM-DD.")
        else:
            reviewed = date_or_none(fields["last_reviewed"])
            if reviewed is None:
                problems.append(f"[DOCS] {rel}: rule=front-matter: last_reviewed "
                                f"{fields['last_reviewed']!r} is not YYYY-MM-DD. Fix: correct the date.")
            else:
                age = (today - reviewed).days
                if age > max_age_days:
                    problems.append(f"[DOCS] {rel}: rule=freshness: last_reviewed {reviewed} is {age} "
                                    f"days old (limit {max_age_days}). Fix: re-read the page, correct it, "
                                    f"then set last_reviewed to today.")
                elif age < 0:
                    problems.append(f"[DOCS] {rel}: rule=freshness: last_reviewed {reviewed} is in the "
                                    f"future. Fix: correct the date.")
        for lineno, token in path_references(body):
            target = (workspace / token)
            inside = ".." not in Path(token).parts
            if not inside or not target.exists():
                problems.append(f"[DOCS] {rel}:{lineno + offset}: rule=path-exists: `{token}` does not "
                                f"exist. Fix: update the reference, or restore the file.")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 PASS, 1 FAIL, 2 bad usage.")
    add_workspace_arg(parser)
    add_today_arg(parser)
    parser.add_argument("--max-age-days", type=int, default=30,
                        help="maximum age of last_reviewed in days (default: 30)")
    args = parser.parse_args(argv)
    workspace = require_workspace(args.workspace)
    return finish(check(workspace, resolve_today(args.today), args.max_age_days))


if __name__ == "__main__":
    raise SystemExit(run_main(main))
