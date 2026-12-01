"""Where a tool gets its data: a named scenario (generated in memory, seeded) or a folder written by gen_logs.py."""

from __future__ import annotations

import argparse
from pathlib import Path

from common import DEFAULT_SEED
from gen_logs import SCENARIOS, Dataset, generate


def add_source_args(parser: argparse.ArgumentParser) -> None:
    group = parser.add_argument_group("data source (one of)")
    group.add_argument("--scenario", help="generate in memory: " + ", ".join(SCENARIOS))
    group.add_argument("--logs", help="a folder written by gen_logs.py (it holds <env>.jsonl, jobs_<env>.json, intake.json)")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED, help=f"seed for --scenario (default {DEFAULT_SEED})")


def load_source(scenario: str | None, logs: str | None, seed: int = DEFAULT_SEED) -> Dataset:
    """Return the data set. Raises ValueError with a readable message when the choice is missing or unknown."""
    if bool(scenario) == bool(logs):
        raise ValueError("choose exactly one of --scenario or --logs")
    if scenario:
        try:
            return generate(scenario, seed)
        except KeyError as exc:
            raise ValueError(exc.args[0]) from exc
    path = Path(logs)
    if not path.is_dir():
        raise ValueError(f"--logs: {logs} is not a folder")
    return Dataset.read(path)
