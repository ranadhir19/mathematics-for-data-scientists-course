#!/usr/bin/env python3
"""Validate the MDS 4.02 companion folder: completeness,
compilation, brief hygiene, and the reference solution reproducing
every published orthonormal, ridge, lasso, geometry and tutorial
exact answer."""
import pathlib
import py_compile
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = [
    "README.md",
    "exercise.md",
    "starter.py",
    "reference_solution.py",
    "validate.py",
]


def main():
    errors = []
    for rel in REQUIRED:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")

    for p in sorted(ROOT.glob("*.py")):
        try:
            py_compile.compile(str(p), doraise=True)
        except Exception as exc:
            errors.append(f"compile failed: {p.name}: {exc}")

    exercise = (ROOT / "exercise.md").read_text()
    for marker in ["pass mark is 70", "1.25", "2.0", "locally", "0.40"]:
        if marker not in exercise:
            errors.append(f"exercise.md missing marker: {marker}")

    out = subprocess.run(
        [sys.executable, str(ROOT / "reference_solution.py")],
        capture_output=True, text=True,
    )
    if out.returncode != 0:
        errors.append(f"reference_solution.py failed: {out.stderr}")
    else:
        text = out.stdout
        for marker in [
            "whiteboard cost(3) 6.0 cost(3.01) 6.0401 finite_rise 0.0401 price_pred 0.04",
            "orthonormal 1.0 1.0 0.0 0.0 0.0",
            "ols [3.0, 0.8] rss at ols 0.36",
            "ridge 1 [1.5, 0.4] rss 2.77 l2_budget 2.41",
            "ridge 3 [0.75, 0.2] rss 5.7825 l2_budget 0.6025",
            "ridge 9 [0.3, 0.08] rss 8.1684",
            "lasso 1 [2.5, 0.3] rss 0.86 l1_budget 2.8",
            "lasso 2 [2.0, 0.0] rss 2.0 l1_budget 2.0",
            "lasso 4 [1.0, 0.0] rss 5.0 l1_budget 1.0",
            "lasso 6 [0.0, 0.0] rss 10.0 l1_budget 0.0",
            "corner L1 size 2.0 corner squared distance to ols 1.64",
            "tutorial p1_l2_budget 1.25 multiplier 4",
            "tutorial p2_l1_budget 2.0 multiplier 2",
            "extension p1_tighten_to_1.15 first_order_rss_rise 0.4",
        ]:
            if marker not in text:
                errors.append(f"reference output missing: {marker}")

    if errors:
        print("VALIDATE FAIL")
        for e in errors:
            print(" -", e)
        return 1

    print("VALIDATE PASS: mds-4.02 folder complete, reference solution "
          "reproduces all published whiteboard, ridge, lasso, geometry "
          "and tutorial exact values.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
