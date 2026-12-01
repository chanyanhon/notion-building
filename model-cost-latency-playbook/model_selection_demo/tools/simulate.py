"""Synthetic cells and noisy readers (SIMULATION).

A document is 20 cells (fields). Each cell has a ground truth, a class (printed, number, handwritten,
blank_box), a shared hardness flag and one "plausible wrong answer" (the confuser). A model reads a
cell with a probability of being wrong that depends on its class accuracy, the effort profile and
whether the cell is hard. Two readers can therefore agree on a wrong value (shared error): that is
what makes escaped HIGH-wrong possible in the pairing analysis.

Noise is KEYED, not sequential (see ``common.seeded``):

* the first draw of a (model, cell) is fixed: it does not depend on the seed;
* each repeat reuses that draw with probability ``consistency`` and redraws otherwise.

So a stable model changes few cells between repeats, an unstable one many, and swapping the validator
leaves every primary reading untouched.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from catalogue import (CLASSES, ERRORS_ON_HARD, FIELDS_PER_CLASS, HARD_SHARE, Model)
from common import seeded

DATA_SEED = 7
CONFUSER_VARIANTS = 4


@dataclass(frozen=True)
class Cell:
    doc: int
    field: str
    cls: str
    truth: str        # '' for blank_box cells
    hard: bool
    confuser: str     # the one plausible wrong answer ('Y', a default written into a blank box, for blank_box)


def field_layout() -> list[tuple[str, str]]:
    """(field name, class) of the 20 fields, in a fixed order."""
    return [(f"{cls}_{i + 1}", cls) for cls in CLASSES for i in range(FIELDS_PER_CLASS[cls])]


def make_cells(n_docs: int, data_seed: int = DATA_SEED) -> list[Cell]:
    """All cells of ``n_docs`` invented documents. Deterministic."""
    cells: list[Cell] = []
    layout = field_layout()
    for doc in range(1, n_docs + 1):
        for name, cls in layout:
            hard = seeded("hard", data_seed, doc, name).random() < HARD_SHARE[cls]
            truth = "" if cls == "blank_box" else f"t{doc}.{name}"
            confuser = "Y" if cls == "blank_box" else f"c{doc}.{name}"
            cells.append(Cell(doc, name, cls, truth, hard, confuser))
    return cells


def error_rates(model: Model, acc_delta: float, cls: str) -> tuple[float, float]:
    """(error probability on easy cells, on hard cells) for a class; the overall class error is preserved
    unless the hard-cell rate has to be capped at 0.95."""
    accuracy = min(1.0, max(0.0, model.accuracy[cls] + acc_delta))
    error = 1.0 - accuracy
    hard_share = HARD_SHARE[cls]
    e_hard = min(0.95, ERRORS_ON_HARD * error / hard_share)
    e_easy = max(0.0, (error - hard_share * e_hard) / (1.0 - hard_share))
    return e_easy, e_hard


def read_cell(model: Model, acc_delta: float, cell: Cell, seed: int, role: str, repeat: int) -> str:
    """One reading of one cell by ``model`` in ``role`` ('primary' or 'validator') for repeat ``repeat``."""
    e_easy, e_hard = error_rates(model, acc_delta, cell.cls)
    fixed = seeded("fix", model.label, cell.doc, cell.field)
    u_fix, v_fix = fixed.random(), fixed.random()
    rep = seeded("rep", seed, role, model.label, cell.doc, cell.field, repeat)
    k, u_rep, v_rep = rep.random(), rep.random(), rep.random()
    u, v = (u_fix, v_fix) if k < model.consistency else (u_rep, v_rep)
    if u >= (e_hard if cell.hard else e_easy):
        return cell.truth
    if cell.cls == "blank_box" or v < model.confuser_rate:
        return cell.confuser
    span = 1.0 - model.confuser_rate
    variant = min(CONFUSER_VARIANTS - 1, int((v - model.confuser_rate) / span * CONFUSER_VARIANTS))
    return f"w{cell.doc}.{cell.field}.{variant}"


def read_all(model: Model, acc_delta: float, cells: Sequence[Cell], seed: int, role: str, repeat: int) -> list[str]:
    """Readings of every cell, in cell order."""
    return [read_cell(model, acc_delta, c, seed, role, repeat) for c in cells]


def agree(primary: str, validator: str) -> bool:
    """HIGH when the readers agree: both empty, or equal. (The service also treats canonical and normalised
    equality as agreement; the invented values have no formatting noise, so equality is the whole rule.)"""
    if not primary and not validator:
        return True
    return primary == validator
