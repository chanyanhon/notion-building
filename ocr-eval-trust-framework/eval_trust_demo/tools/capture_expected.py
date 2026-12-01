#!/usr/bin/env python3
"""Regenerate EXPECTED_OUTPUT.md by actually running the demo commands. SIMULATION data only.

Every command below is run in order, against one fresh temporary work folder that plays the role of the
demo folder (the tools write datasets/, runs/, cases/ and local_sources/ into the current folder), and its real
output (stdout and stderr in the order they were written) and exit code are written into EXPECTED_OUTPUT.md.
With --check nothing is written and the exit code is 1 when the file on disk is out of date (the test suite
uses this, so the documented output cannot silently go stale).
check_parity.py is NOT part of this file: it needs the real repository next to the demo.

Exit codes: 0 up to date or written, 1 out of date (--check), 2 bad usage.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DEMO_ROOT  # noqa: E402

TARGET = DEMO_ROOT / "EXPECTED_OUTPUT.md"
D = "datasets/invoice_demo"
LED, SYN, GATE, VAR, PIN = "ledger.py", "synth.py", "abgate.py", "variance.py", "pin.py"
BU = f"{D}/bu_reported_cases/20261123"


def add(version, op, field, expect, ticket="TKT-2", kind="owner_rule", trigger="gt_error", ds=D, key="title_typo", **opts):
    """An add-change command line (everything after tools/)."""
    args = [LED, "add-change", "--dataset-dir", ds, "--version", version, "--ticket", ticket, "--trigger", trigger,
            "--decision-key", key, "--field", field, "--op", op, "--expect-changed", str(expect),
            "--confirmation-kind", kind, "--confirmation-ref", "owner-rule" if kind == "owner_rule" else "ref-1",
            "--reason", opts.pop("reason", "capture")]
    for name, value in opts.items():
        args += ["--" + name.replace("_", "-"), value]
    return args


TITLE_FIX = add("v1.1", "replace_exact", "docTitle", 60, from_value="INVOCE", to_value="INVOICE", reason="typo on every row")
SCORE = [GATE, "score", "--runs"]

# (heading, what to notice, arguments after tools/). An entry with an empty heading continues the moment above.
# Arguments that start with '@' are set-up actions of this script, shown as the shell line they stand for.
MOMENTS: list[tuple[str, str, list[str]]] = [
    ("Generate the synthetic world", "60 documents with a deliberate typo in docTitle on every row (a legacy root, v1.0), three scoped BU cases, and two local source files. Every value is invented (SIMULATION).",
     [SYN, "data", "--root", "."]),
    ("", "", [SYN, "source", "--root", "."]),
    ("", "", [LED, "list", "--dataset-dir", D]),
    ("The wrong ground truth moves the score by itself", "The same predictions, scored twice. The accuracy jump is the title typo, not the product. Each score line carries the first 8 characters of the ground-truth hash: the identity of the number.",
     [SYN, "runs", "--root", ".", "--scenario", "aa_noise"]),
    ("", "", SCORE + ["runs/aa_noise", "--gt", f"{D}/versions/v1.0", "--run", "baseline_r1"]),
    ("A change needs a decision of the user", "A draft child is created. A change without a recorded decision is refused (exit 1).",
     [LED, "new", "--dataset-dir", D, "--from", "v1.0", "--to", "v1.1"]),
    ("", "", TITLE_FIX),
    ("A decision made by the agent does not count", "Only a decision decided by the user is accepted.",
     [LED, "decide", "--ticket", "TKT-2", "--key", "title_typo", "--choice", "fix the title", "--decided-by", "agent"]),
    ("", "", TITLE_FIX),
    ("Customer-data fields never reach the ledger", "A value change is allowed only for the two public fields of the demo. Customer-data columns come in through a local source file (moment 13).",
     [LED, "decide", "--ticket", "TKT-2", "--key", "title_typo", "--choice", "fix the title on every row"]),
    ("", "", add("v1.1", "set_if_blank", "vendorName", 1, value="X")),
    ("The chain is linear", "v1.0 already has a child (v1.1), so a second child of v1.0 is refused: build on the newest.",
     [LED, "new", "--dataset-dir", D, "--from", "v1.0", "--to", "v1.2"]),
    ("Record, apply, verify, freeze", "The change states its expected count (60). apply rebuilds the ground truth from the parent and refuses a different count. freeze pins both hashes.",
     TITLE_FIX),
    ("", "", [LED, "apply", "--dataset-dir", D, "--version", "v1.1"]),
    ("", "", [LED, "verify", "--dataset-dir", D, "--all"]),
    ("", "", [LED, "freeze", "--dataset-dir", D, "--version", "v1.1", "--approved-by", "reviewer"]),
    ("", "", [LED, "list", "--dataset-dir", D]),
    ("", "", [LED, "log", "--dataset-dir", D]),
    ("A frozen version is never edited", "Exit 1: create a child instead.",
     add("v1.1", "set_if_blank", "docTitle", 1, value="INVOICE")),
    ("The corrected ground truth moves the score", "Same predictions as moment 2, a different ground-truth hash, a much higher accuracy.",
     SCORE + ["runs/aa_noise", "--gt", f"{D}/versions/v1.1", "--run", "baseline_r1"]),
    ("A hand edit is caught", "One byte is appended to the frozen ground truth (the set-up line shows how). verify rebuilds it from the parent and the change list and refuses. After the undo it verifies again.",
     ["@hand-edit", f"{D}/versions/v1.1/ground_truth/ground_truth.csv"]),
    ("", "", [LED, "verify", "--dataset-dir", D, "--all"]),
    ("", "", ["@undo-edit", f"{D}/versions/v1.1/ground_truth/ground_truth.csv"]),
    ("", "", [LED, "verify", "--dataset-dir", D, "--all"]),
    ("A wrong expected count stops apply", "A disposable copy of the legacy root is used so the main chain stays clean. The change expects 59 cells and would change 60: apply refuses and writes nothing.",
     ["@copy", f"{D}/versions/v1.0", "datasets/probe_demo/versions/v1.0"]),
    ("", "", [LED, "new", "--dataset-dir", "datasets/probe_demo", "--from", "v1.0", "--to", "v1.1"]),
    ("", "", add("v1.1", "replace_exact", "docTitle", 59, ds="datasets/probe_demo", from_value="INVOCE", to_value="INVOICE")),
    ("", "", [LED, "apply", "--dataset-dir", "datasets/probe_demo", "--version", "v1.1"]),
    ("A pipeline probe alone cannot freeze", "The change is applied, but it rests on a probe only. freeze needs a bu or owner_rule confirmation.",
     ["@copy", f"{D}/versions/v1.0", "datasets/probe2_demo/versions/v1.0"]),
    ("", "", [LED, "new", "--dataset-dir", "datasets/probe2_demo", "--from", "v1.0", "--to", "v1.1"]),
    ("", "", add("v1.1", "replace_exact", "docTitle", 60, ds="datasets/probe2_demo", kind="pipeline_probe", from_value="INVOCE", to_value="INVOICE")),
    ("", "", [LED, "apply", "--dataset-dir", "datasets/probe2_demo", "--version", "v1.1"]),
    ("", "", [LED, "freeze", "--dataset-dir", "datasets/probe2_demo", "--version", "v1.1", "--approved-by", "reviewer"]),
    ("Add a column and fill it from a local source", "add_column writes a header only. fill_from_file records the file NAME and its SHA-256, never the values; the values stay in the git-ignorable local file. 60 new cells, 50 filled.",
     [LED, "new", "--dataset-dir", D, "--from", "v1.1", "--to", "v1.2"]),
    ("", "", add("v1.2", "add_column", "taxId", 60, trigger="schema_change", label="Tax id")),
    ("", "", add("v1.2", "fill_from_file", "taxId", 50, trigger="bu_rule", kind="bu", source="local_sources/tax_ids.csv")),
    ("", "", [LED, "apply", "--dataset-dir", D, "--version", "v1.2"]),
    ("", "", [LED, "freeze", "--dataset-dir", D, "--version", "v1.2", "--approved-by", "reviewer"]),
    ("Replace values, drop a column, keep some documents", "replace_from_file overwrites cells that differ from the source (5). drop_column removes a column (60 cells). keep_documents keeps the documents whose file name contains a pattern and removes the rest (51).",
     [LED, "new", "--dataset-dir", D, "--from", "v1.2", "--to", "v1.3"]),
    ("", "", add("v1.3", "replace_from_file", "taxId", 5, trigger="gt_error", kind="bu", source="local_sources/tax_ids_corrected.csv")),
    ("", "", add("v1.3", "drop_column", "memo", 60, trigger="policy_change")),
    ("", "", add("v1.3", "keep_documents", "FileName", 51, trigger="policy_change", value="DOC_00")),
    ("", "", [LED, "apply", "--dataset-dir", D, "--version", "v1.3"]),
    ("", "", [LED, "verify", "--dataset-dir", D, "--all"]),
    ("", "", [LED, "freeze", "--dataset-dir", D, "--version", "v1.3", "--approved-by", "reviewer"]),
    ("", "", [LED, "log", "--dataset-dir", D]),
    ("The newest-frozen pin check", "A plan that pins v1.0 while v1.1, v1.2 and v1.3 are frozen descendants is a problem (exit 1) until the user's decision with the key dataset_version is recorded.",
     [PIN, "check", "--dataset-dir", D, "--pin", "invoice_demo:v1.0"]),
    ("", "", [PIN, "check", "--dataset-dir", D, "--pin", "invoice_demo:v1.3"]),
    ("", "", [LED, "decide", "--ticket", "TKT-9", "--key", "dataset_version", "--choice", "stay on v1.0 for this ticket"]),
    ("", "", [PIN, "check", "--dataset-dir", D, "--pin", "invoice_demo:v1.0", "--ticket", "TKT-9"]),
    ("The simulated scenarios", "Five scenarios; each writes 3 baseline and 3 candidate repeats with an invented execution contract. Scoring below uses the frozen v1.1 (the later versions change the columns).",
     [SYN, "scenarios"]),
    ("A good fix passes", "The BU document improves, nothing else moves beyond the noise. Exit 0. This is evidence on invented data, not an approval.",
     [SYN, "runs", "--root", ".", "--scenario", "good_fix"]),
    ("", "", SCORE + ["runs/good_fix", "--gt", f"{D}/versions/v1.1", "--bu-gt", BU]),
    ("", "", [GATE, "gate", "--runs", "runs/good_fix", "--target", "vendorName"]),
    ("The same gate in strict mode", "No noise tolerance: the worst candidate repeat against the worst baseline repeat exactly.",
     [GATE, "gate", "--runs", "runs/good_fix", "--target", "vendorName", "--strict"]),
    ("The BU-only trap", "The BU document is fixed, eight other documents and an older BU case get worse. The gate names them. Exit 1.",
     [SYN, "runs", "--root", ".", "--scenario", "bu_only_trap"]),
    ("", "", SCORE + ["runs/bu_only_trap", "--gt", f"{D}/versions/v1.1", "--bu-gt", BU]),
    ("", "", [GATE, "gate", "--runs", "runs/bu_only_trap", "--target", "vendorName"]),
    ("The A/A control", "The candidate is identical to the baseline. The gate passes with noise tolerance, and the noise floor line shows how many cells move by chance.",
     [SYN, "runs", "--root", ".", "--scenario", "aa_noise"]),
    ("", "", SCORE + ["runs/aa_noise", "--gt", f"{D}/versions/v1.1", "--bu-gt", BU]),
    ("", "", [GATE, "gate", "--runs", "runs/aa_noise", "--target", "vendorName"]),
    ("A latency regression", "Quality is fine, the candidate is about 60 percent slower. Exit 1 on p95.",
     [SYN, "runs", "--root", ".", "--scenario", "latency_regress"]),
    ("", "", SCORE + ["runs/latency_regress", "--gt", f"{D}/versions/v1.1", "--bu-gt", BU]),
    ("", "", [GATE, "gate", "--runs", "runs/latency_regress", "--target", "vendorName"]),
    ("A different execution contract is not comparable", "The candidate ran at a lower image resolution. The numbers look fine, but the arms were not measured the same way: NOT_COMPARABLE, exit 2.",
     [SYN, "runs", "--root", ".", "--scenario", "contract_drift"]),
    ("", "", SCORE + ["runs/contract_drift", "--gt", f"{D}/versions/v1.1", "--bu-gt", BU]),
    ("", "", [GATE, "gate", "--runs", "runs/contract_drift", "--target", "vendorName"]),
    ("Arms scored against different ground truth are not comparable", "Three baseline repeats are scored against v1.0, the rest against v1.1. Exit 2, with the reason.",
     SCORE + ["runs/good_fix", "--gt", f"{D}/versions/v1.0", "--run", "baseline_r1", "--run", "baseline_r2", "--run", "baseline_r3"]),
    ("", "", [GATE, "gate", "--runs", "runs/good_fix", "--target", "vendorName"]),
    ("", "", SCORE + ["runs/good_fix", "--gt", f"{D}/versions/v1.1", "--bu-gt", BU]),
    ("A missing item is UNAVAILABLE, never comparable", "Legacy runs without an execution contract. The gate does not guess: UNAVAILABLE, exit 3.",
     [SYN, "runs", "--root", ".", "--scenario", "good_fix", "--no-contract"]),
    ("", "", SCORE + ["runs/good_fix", "--gt", f"{D}/versions/v1.1", "--bu-gt", BU]),
    ("", "", [GATE, "gate", "--runs", "runs/good_fix", "--target", "vendorName"]),
    ("Latency under load is load evidence", "All runs used 3 workers (the same contract on both arms). The quality gates still apply; the p95 gate is shown but not applied (a demo choice).",
     [SYN, "runs", "--root", ".", "--scenario", "good_fix", "--concurrency", "3"]),
    ("", "", SCORE + ["runs/good_fix", "--gt", f"{D}/versions/v1.1", "--bu-gt", BU]),
    ("", "", [GATE, "gate", "--runs", "runs/good_fix", "--target", "vendorName"]),
    ("Stability across three repeats", "How often the VALUE repeats, not whether it is right. With three repeats any disagreement is below 80 percent, so MEDIUM cannot occur.",
     [VAR, "--runs", "runs/aa_noise", "--arm", "baseline"]),
    ("Stability across five repeats", "With five repeats one disagreement is exactly 80 percent: MEDIUM exists.",
     [SYN, "runs", "--root", ".", "--scenario", "aa_noise", "--repeats", "5"]),
    ("", "", [VAR, "--runs", "runs/aa_noise", "--arm", "baseline"]),
]


def act(args: list[str], work: Path) -> tuple[str, str, int]:
    """Run a set-up action; return (displayed shell line, output, exit code)."""
    kind = args[0]
    if kind == "@copy":
        shutil.copytree(work / args[1], work / args[2])
        return f"cp -R {args[1]} {args[2]}", "", 0
    path = work / args[1]
    backup = path.with_name(path.name + ".bak")
    if kind == "@hand-edit":
        backup.write_bytes(path.read_bytes())
        path.write_bytes(path.read_bytes() + b"x")
        return f"printf x >> {args[1]}    # a hand edit", "", 0
    shutil.copyfile(backup, path)
    backup.unlink()
    return f"cp {args[1]}.bak {args[1]}    # undo the hand edit", "", 0


def run(args: list[str], work: Path) -> tuple[str, str, int]:
    """Run ``python3 -B tools/<args>`` from the work folder; return (shown command, stdout+stderr in order, exit code)."""
    if args[0].startswith("@"):
        return act(args, work)
    env = dict(os.environ, PYTHONUNBUFFERED="1", PYTHONDONTWRITEBYTECODE="1")
    result = subprocess.run([sys.executable, "-B", str(DEMO_ROOT / "tools" / args[0]), *args[1:]], cwd=work, env=env,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, check=False)
    return "python3 -B tools/" + " ".join(args), result.stdout.rstrip("\n"), result.returncode


def build() -> str:
    """Run every command and return the Markdown text."""
    parts = [
        "# Expected output\n",
        "Real output captured by `python3 -B tools/capture_expected.py` (it runs every command below, in this order, "
        "in one fresh temporary work folder that plays the role of the demo folder, and writes this file). "
        "Commands are shown as if run from the `eval_trust_demo/` folder. Nothing depends on the date or on random "
        "state, so the output is the same on any day. "
        "**SIMULATION: every document, value, ticket id, hash and number is invented.** "
        "Several moments consist of more than one command: the commands of one moment are shown one after the other. "
        "A non-zero exit code is part of the lesson (1 is a refused rule or a FAIL, 2 is NOT_COMPARABLE or bad usage, "
        "3 is UNAVAILABLE) and is shown under each block. Set-up lines that start with `cp` or `printf` are done by the "
        "capture script, not by a demo tool. Hashes are those of the synthetic files.\n",
    ]
    number = 0
    with tempfile.TemporaryDirectory(prefix="trust_demo_capture_") as tmp:
        work = Path(tmp)
        for heading, notice, args in MOMENTS:
            shown, output, code = run(args, work)
            if heading:
                number += 1
                parts.append(f"## {number}. {heading}\n")
                parts.append(f"{notice}\n")
            body = f"$ {shown}\n{output}" if output else f"$ {shown}"
            parts.append(f"```\n{body}\n```\n")
            parts.append(f"Exit code: {code}\n")
    return "\n".join(parts)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0],
                                     epilog="Exit codes: 0 ok, 1 out of date (--check), 2 bad usage.")
    parser.add_argument("--check", action="store_true", help="do not write; exit 1 if EXPECTED_OUTPUT.md is out of date")
    args = parser.parse_args(argv)
    text = build()
    if args.check:
        current = TARGET.read_text(encoding="utf-8") if TARGET.is_file() else ""
        print("PASS" if current == text else "FAIL: EXPECTED_OUTPUT.md is out of date; run capture_expected.py")
        return 0 if current == text else 1
    TARGET.write_text(text, encoding="utf-8")
    print(f"wrote {TARGET.name} ({sum(1 for m in MOMENTS)} commands in {sum(1 for m in MOMENTS if m[0])} moments)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
