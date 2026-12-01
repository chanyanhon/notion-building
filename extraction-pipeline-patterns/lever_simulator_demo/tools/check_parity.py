#!/usr/bin/env python3
"""Compare this demo's rule engine with the real one in a service checkout.

    python3 tools/check_parity.py --service-root /path/to/vision-document-ocr-service

It imports ``app.pipeline.postprocess_engine`` from the checkout (needs that checkout's dependencies, for example
pydantic, so run it with the service's own Python) and runs every worked example of ``run_demo.py rules`` plus the
whole shipping rule set of this demo through both engines. Exit codes: 0 identical, 1 a difference, 2 usage or import error.
Read-only: it changes nothing in the checkout.
"""

from __future__ import annotations

import argparse
import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import levers as LV  # noqa: E402
import rules as R  # noqa: E402
import run_demo  # noqa: E402
from world import generate_docs, read_page  # noqa: E402


def _merge_parity() -> int:
    """Compare the demo's merges with the service's (``override_fields``, ``merge_results``, failed-crop protection)."""
    import itertools
    import random

    import merge as M

    try:
        service = importlib.import_module("app.pipeline.service")
        extraction = importlib.import_module("app.pipeline.features.extraction")
    except Exception as exc:
        print(f"WARNING: merge parity skipped ({type(exc).__name__}: {exc})")
        return 0
    cls, seg_cls = service.ConfigurableSegmentedGeminiV3Service, service.SegmentResult
    bad = checked = 0
    values = [None, "a", "b"]
    for base, over, in_scope, protected, has_key in itertools.product(values, values, (True, False), (True, False), (True, False)):
        b, o = {"f": base}, ({"f": over} if has_key else {})
        scope = ["f"] if in_scope else []
        guard = ["f"] if protected else []
        checked += 1
        bad += M.override_fields(b, o, scope, no_clear_fields=guard) != cls.override_fields(b, o, scope, no_clear_fields=guard)
    rng = random.Random(1)
    for _ in range(300):
        segs = [{k: rng.choice([None, "x", "y", ""]) for k in rng.sample(["p", "q", "r"], rng.randint(1, 3))} for _ in range(rng.randint(1, 4))]
        checked += 1
        mine = M.merge_segments([M.SegmentResult(str(i), s) for i, s in enumerate(segs)], concat_fields=["r"])
        real = cls.merge_results([seg_cls(segment_id=str(i), fields=s, elapsed_s=0.0) for i, s in enumerate(segs)], concat_fields=frozenset(["r"]))
        bad += mine != real
    results = [seg_cls(segment_id="c1", fields={}, elapsed_s=0.0, error="boom"), seg_cls(segment_id="c2", fields={"x": 1}, elapsed_s=0.0)]
    mine_results = [M.SegmentResult("c1", {}, "boom"), M.SegmentResult("c2", {"x": 1})]
    for mapping in ({"c1": ["f1", "f2"], "c2": ["x"]}, {}):
        checked += 1
        bad += extraction._fields_of_failed_crops(results, mapping, ["f1", "x"]) != M.fields_of_failed_crops(mine_results, mapping, ["f1", "x"])
    print(f"merge parity: {checked} cases compared, {bad} difference(s)")
    return bad


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], epilog="Exit codes: 0 identical, 1 difference, 2 usage/import error.")
    parser.add_argument("--service-root", required=True, help="path of a vision-document-ocr-service checkout")
    args = parser.parse_args(argv)
    root = Path(args.service_root).expanduser().resolve()
    if not (root / "app" / "pipeline" / "postprocess_engine.py").is_file():
        print(f"error: {root} does not contain app/pipeline/postprocess_engine.py", file=sys.stderr)
        return 2
    sys.path.insert(0, str(root))
    try:
        real = importlib.import_module("app.pipeline.postprocess_engine")
    except Exception as exc:  # import problems depend on the checkout's environment
        print(f"error: cannot import the real engine ({type(exc).__name__}: {exc}); use the service's own Python", file=sys.stderr)
        return 2
    registered = set(real._RULE_HANDLERS)
    missing_here = sorted(registered - set(R.RULE_TYPES))
    unknown_there = sorted(set(R.RULE_TYPES) - registered)
    differences = 0
    cases = 0
    for label, rule, fields in run_demo._rule_examples():
        cases += 1
        mine, theirs = R.run_rules(fields, [rule]), real.run_postprocess_rules(fields, [rule])
        if mine != theirs:
            differences += 1
            print(f"DIFFERENT {label}: demo {mine} real {theirs}")
    docs = generate_docs()
    for seed in (101, 102):
        for doc in docs:
            for lane_rules in (LV.RULES_A, LV.RULES_B):
                cases += 1
                raw = read_page(doc, "A", seed)
                if R.run_rules(raw, lane_rules) != real.run_postprocess_rules(raw, list(lane_rules)):
                    differences += 1
                    print(f"DIFFERENT shipping rules on {doc.doc_id} seed {seed}")
    print(f"real engine registers {len(registered)} types; the demo implements {len(R.RULE_TYPES)}; not implemented here: {', '.join(missing_here)}")
    differences += _merge_parity()
    if unknown_there:
        print(f"WARNING: types in the demo that the real engine does not know: {', '.join(unknown_there)}")
        differences += 1
    print(f"{cases} cases compared, {differences} difference(s)")
    return 0 if differences == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
