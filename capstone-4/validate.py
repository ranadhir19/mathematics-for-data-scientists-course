#!/usr/bin/env python3
"""Validate the MDS Capstone 4 companion folder: completeness,
compilation, brief hygiene, the starter helper carrying the
planted square-clipping defect exactly as designed, and the
reference solution reproducing the published numbers (start,
projected gradient descent, projected Adam, the starter run,
and the information reading)."""
import pathlib
import py_compile
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = ["README.md", "exercise.md", "starter.py",
            "reference_solution.py", "writeup_template.md",
            "validate.py"]


def main():
    errors = []
    for rel in REQUIRED:
        p = ROOT / rel
        if not p.exists() or p.stat().st_size == 0:
            errors.append(f"missing or empty: {rel}")
    for p in ROOT.rglob("*.py"):
        try:
            py_compile.compile(str(p), doraise=True)
        except Exception as exc:
            errors.append(f"compile failed: {p.name}: {exc}")
    exercise = (ROOT / "exercise.md").read_text()
    for marker in ["pass mark is 70", "redo",
                   "stands above the points", "0.326254",
                   "0.0361"]:
        if marker not in exercise:
            errors.append(f"exercise.md missing marker: {marker}")

    # The starter must carry the planted defect: clip_square
    # clips each coordinate separately (a square, not a circle),
    # so the point (1, -0.5) passes through unchanged although
    # its length is about 1.118, outside the budget.
    sys.path.insert(0, str(ROOT))
    import starter
    w, b = starter.clip_square(1.0, -0.5)
    if (round(w, 4), round(b, 4)) != (1.0, -0.5):
        errors.append("starter clip_square no longer passes "
                      "(1, -0.5) through unchanged")
    import numpy as np
    if abs(np.hypot(1.0, -0.5) - 1.118034) > 1e-5:
        errors.append("starter defect geometry changed")
    out = subprocess.run(
        [sys.executable, str(ROOT / "starter.py")],
        capture_output=True, text=True)
    if out.returncode != 0:
        errors.append(f"starter.py failed: {out.stderr}")
    elif "starter final 1.0 -0.5 norm 1.118 loss 0.321" not in out.stdout:
        errors.append(f"starter output unexpected: {out.stdout}")

    # The reference solution must reproduce the published numbers.
    out = subprocess.run(
        [sys.executable, str(ROOT / "reference_solution.py")],
        capture_output=True, text=True)
    if out.returncode != 0:
        errors.append(f"reference_solution.py failed: {out.stderr}")
    else:
        text = out.stdout
        for marker in ["start loss and gradient",
                       "(0.6931471805599453, -0.875, 0.0)",
                       "GD final 0.9531 -0.3025 loss 0.3263 norm 1.0",
                       "multiplier 0.0361",
                       "Adam final 0.8955 -0.445 loss 0.3294",
                       "starter final 1.0 -0.5 norm 1.118 loss 0.321",
                       "final loss nats 0.3263 bits 0.4707 "
                       "perplexity 1.3858",
                       "gain over coin flip 0.3669 accuracy 0.75 "
                       "worst charge 1.0705"]:
            if marker not in text:
                errors.append(f"reference output missing: {marker}")

    if errors:
        print("VALIDATE FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print("VALIDATE PASS: folder complete, starter square-clipping "
          "defect present as designed, reference solution "
          "reproduces the published numbers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
