#!/usr/bin/env python3
"""Generate (or check) the synthetic files under data/.

* data/baseline_cells.csv  - every cell (document, layout, field, primary, validator,
                             truth) of the baseline scenario, seed 1, 60 documents.
                             Score it with: run_demo.py metrics --cells-csv data/baseline_cells.csv
* data/compare_pairs.csv   - the synthetic reading pairs used by: run_demo.py compare

Both files are fully synthetic and reproducible. With --check nothing is written and the
exit code is 1 if a file on disk differs from what the generator produces.

Exit codes: 0 ok, 1 out of date (--check), 2 bad usage.
"""

from __future__ import annotations

import argparse
import csv
import io
import sys
from pathlib import Path
from typing import Iterable

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA_DIR  # noqa: E402
from scenarios import COMPARE_PAIRS, DEFAULT_DOCS, DEFAULT_SEED, Cell, generate_cells  # noqa: E402

CELLS_FILE = "baseline_cells.csv"
PAIRS_FILE = "compare_pairs.csv"
CELL_COLUMNS = ("doc", "layout", "field", "primary", "validator", "truth")
PAIR_COLUMNS = ("label", "field", "primary", "validator")


def _csv_text(columns: tuple[str, ...], rows: Iterable[Iterable[str]]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(columns)
    writer.writerows(rows)
    return buffer.getvalue()


def cells_csv_text(cells: Iterable[Cell]) -> str:
    """CSV text for cells."""
    return _csv_text(CELL_COLUMNS, ([getattr(c, col) for col in CELL_COLUMNS] for c in cells))


def pairs_csv_text() -> str:
    """CSV text for the comparator demo pairs."""
    return _csv_text(PAIR_COLUMNS, COMPARE_PAIRS)


def _require_columns(reader: csv.DictReader, required: tuple[str, ...], path: Path) -> None:
    missing = [col for col in required if col not in (reader.fieldnames or [])]
    if missing:
        raise ValueError(f"{path.name} is missing required column(s): {', '.join(missing)}")


def read_cells_csv(path: Path) -> list[Cell]:
    """Read a cells CSV (as written by this tool) back into cells."""
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        _require_columns(reader, CELL_COLUMNS, path)
        return [Cell(**{col: row[col] for col in CELL_COLUMNS}) for row in reader]


def read_pairs_csv(path: Path) -> list[tuple[str, str, str, str]]:
    """Read a pairs CSV into (label, field, primary, validator) tuples."""
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        _require_columns(reader, PAIR_COLUMNS, path)
        return [tuple(row[col] for col in PAIR_COLUMNS) for row in reader]  # type: ignore[misc]


def expected_files() -> dict[Path, str]:
    """Path -> text that the generator produces."""
    return {
        DATA_DIR / CELLS_FILE: cells_csv_text(generate_cells("baseline", seed=DEFAULT_SEED, n_docs=DEFAULT_DOCS)),
        DATA_DIR / PAIRS_FILE: pairs_csv_text(),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 ok, 1 out of date (--check), 2 bad usage.")
    parser.add_argument("--check", action="store_true", help="do not write; exit 1 if a data file is out of date")
    args = parser.parse_args(argv)
    stale = []
    for path, text in expected_files().items():
        current = path.read_text(encoding="utf-8") if path.is_file() else None
        if args.check:
            if current != text:
                stale.append(path.name)
        else:
            DATA_DIR.mkdir(exist_ok=True)
            path.write_text(text, encoding="utf-8")
            print(f"wrote data/{path.name}")
    if args.check:
        print("PASS: data/ is up to date" if not stale else f"FAIL: out of date: {', '.join(stale)}; run generate_data.py")
        return 1 if stale else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
