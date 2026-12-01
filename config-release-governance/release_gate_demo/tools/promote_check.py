#!/usr/bin/env python3
"""Check whether SOURCE can be promoted to TARGET with Rebase and fast-forward (SIMULATION of the real check).

Mirrors ocr_eval_projects/scripts/bugfix/uat_promote_check.py and its library
(ocr_eval_projects/uat_promote.py) as read for this series:
  * commits only on the target:  source..target   (by commit id)
  * commits promoted:            target..source
  * verdict order: BLOCKED (target has commits the source lacks), NOTHING (nothing to promote),
    REVIEW (commits of tickets not on the --tickets list), SAFE
  * exit code 0 for SAFE and REVIEW, 1 for BLOCKED and NOTHING
  * --write-description is cut to 4000 characters; it lists at most 40 promoted commits and
    20 'other ticket' and 20 'only on target' commits
The real script reads a git clone and fetches origin; the demo reads a JSON repo (gitsim).
Differences (demo choices): default names are `develop` and `uat` (the real defaults carry an
`origin/` prefix), `--no-fetch` is accepted and does nothing, ticket keys are letters (TKT-A),
and the BLOCKED advice does not name a team.

Exit codes: 0 SAFE or REVIEW, 1 BLOCKED or NOTHING, 2 bad usage.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from common import DemoError, EXIT_FAIL, EXIT_OK, EXIT_USAGE, work_dir
from gitsim import Repo, tickets_in, tree_diff_count

MAX_DESCRIPTION = 4000


def _rows(repo: Repo, ids: list[str]) -> list[dict[str, Any]]:
    return [{"sha": c, "subject": repo.commits[c]["subject"], "tickets": tickets_in(repo.commits[c]["subject"])}
            for c in ids]


def assess(repo: Repo, source: str, target: str, expected_tickets: list[str] | None = None) -> dict[str, Any]:
    """Facts and verdict for promoting *source* into *target* (same logic and order as the real library)."""
    target_only = _rows(repo, repo.only_on(target, source))
    promoted = _rows(repo, repo.only_on(source, target))
    changed = tree_diff_count(repo.tree(target), repo.tree(source))
    expected = {t.upper() for t in (expected_tickets or [])}
    unexpected = [c for c in promoted if expected and not (set(c["tickets"]) & expected)]
    if target_only:
        verdict = "BLOCKED"
        advice = (
            f"{target} has {len(target_only)} commit(s) that {source} lacks. "
            "Rebase and fast-forward would rewrite them or diverge again: review the "
            "diff with the owner or use Merge (no fast-forward)."
        )
    elif not promoted:
        verdict = "NOTHING"
        advice = f"{target} already contains {source}: nothing to promote."
    elif unexpected:
        verdict = "REVIEW"
        advice = (
            f"{target} is an ancestor of {source} (safe for Rebase and fast-forward), but "
            f"{len(unexpected)} commit(s) belong to other tickets and would go to UAT too."
        )
    else:
        verdict = "SAFE"
        advice = (
            f"{target} is an ancestor of {source}: choose Rebase and fast-forward, "
            "no commit is rewritten and no merge commit is added."
        )
    return {
        "source": source,
        "target": target,
        "source_sha": repo.tip(source) or "none",
        "target_sha": repo.tip(target) or "none",
        "target_only_count": len(target_only),
        "target_only": target_only,
        "promoted": promoted,
        "unexpected": unexpected,
        "content_diff_tail": f"{changed} file(s) changed" if changed else "no difference",
        "verdict": verdict,
        "advice": advice,
    }


def render_description(result: dict[str, Any], expected_tickets: list[str] | None = None) -> str:
    """Pull request description with the check result (kept under 4000 characters)."""
    lines = [
        f"## Promote {result['source']} ({result['source_sha']}) to {result['target']} ({result['target_sha']})",
        "",
        "### Pre-push check",
        f"- Commits on {result['target']} that {result['source']} lacks: **{result['target_only_count']}** (must be 0)",
        f"- Commits this PR promotes: **{len(result['promoted'])}**",
        f"- Content difference: {result['content_diff_tail']}",
        f"- Verdict: **{result['verdict']}**. {result['advice']}",
    ]
    if expected_tickets:
        lines.append(f"- Expected tickets: {', '.join(expected_tickets)}")
    lines += ["", "### Commits promoted"]
    for commit in result["promoted"][:40]:
        lines.append(f"- {commit['sha']} {commit['subject']}")
    if len(result["promoted"]) > 40:
        lines.append(f"- ... and {len(result['promoted']) - 40} more")
    if result["unexpected"]:
        lines += ["", "### Commits of other tickets (review before completing)"]
        for commit in result["unexpected"][:20]:
            lines.append(f"- {commit['sha']} {commit['subject']}")
    if result["target_only"]:
        lines += ["", f"### Commits only on {result['target']}"]
        for commit in result["target_only"][:20]:
            lines.append(f"- {commit['sha']} {commit['subject']}")
    lines += [
        "",
        "### How to complete",
        "Use **Rebase and fast-forward** only when the verdict is SAFE (or REVIEW and the "
        "other tickets are accepted). After completing, the source and the target must show "
        "the same commit hash.",
    ]
    return ("\n".join(lines) + "\n")[:MAX_DESCRIPTION]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 SAFE or REVIEW, 1 BLOCKED or NOTHING, 2 bad usage.")
    parser.add_argument("--repo", type=Path, default=None, help="JSON repo (default: <work>/repo.json)")
    parser.add_argument("--work", default=None)
    parser.add_argument("--source", default="develop")
    parser.add_argument("--target", default="uat")
    parser.add_argument("--tickets", default="", help="comma separated tickets expected in this promotion")
    parser.add_argument("--no-fetch", action="store_true", help="accepted for parity; the demo never fetches")
    parser.add_argument("--write-description", type=Path, default=None)
    args = parser.parse_args(argv)

    tickets = [t.strip() for t in args.tickets.split(",") if t.strip()]
    try:
        repo = Repo.load(args.repo or work_dir(args.work) / "repo.json")
        result = assess(repo, args.source, args.target, tickets)
    except DemoError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return EXIT_USAGE
    print(f"{result['source']} {result['source_sha']}  ->  {result['target']} {result['target_sha']}")
    print(f"commits only on {result['target']}: {result['target_only_count']} (must be 0)")
    print(f"commits promoted: {len(result['promoted'])}")
    for commit in result["promoted"]:
        print(f"  {commit['sha']} {commit['subject']}")
    for commit in result["unexpected"]:
        print(f"  [other ticket] {commit['sha']} {commit['subject']}")
    for commit in result["target_only"]:
        print(f"  [only on {result['target']}] {commit['sha']} {commit['subject']}")
    print(f"content difference: {result['content_diff_tail']}")
    print(f"VERDICT: {result['verdict']} - {result['advice']}")
    if args.write_description:
        args.write_description.write_text(render_description(result, tickets), encoding="utf-8")
        print(f"description written: {args.write_description.name}")
    return EXIT_OK if result["verdict"] in ("SAFE", "REVIEW") else EXIT_FAIL


if __name__ == "__main__":
    raise SystemExit(main())
