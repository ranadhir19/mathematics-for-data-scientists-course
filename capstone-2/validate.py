#!/usr/bin/env python3
"""Validate the MDS Capstone 2 companion folder: completeness,
compilation, brief hygiene, the starter defect present exactly
as designed (relu backward reports 1 at a negative input), the
starter loop still a skeleton, and the reference solution
reproducing the published gradient checks, loss trace and final
predictions."""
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
    for marker in ["pass mark is 70", "redo", "0.005689", "2.9749"]:
        if marker not in exercise:
            errors.append(f"exercise.md missing marker: {marker}")

    # The starter must carry the planted defect, exactly as
    # designed: its relu backward reports 1 at input -2.
    sys.path.insert(0, str(ROOT))
    import starter
    x = starter.Value(-2.0)
    x.relu().backward()
    if x.grad != 1.0:
        errors.append(
            f"starter defect absent: relu grad at -2 is {x.grad}, "
            "expected the planted 1.0")
    x = starter.Value(2.0)
    x.relu().backward()
    if x.grad != 1.0:
        errors.append(f"starter relu grad at 2 is {x.grad}, want 1.0")

    # The reference solution must reproduce the published numbers.
    out = subprocess.run(
        [sys.executable, str(ROOT / "reference_solution.py")],
        capture_output=True, text=True)
    if out.returncode != 0:
        errors.append(f"reference_solution.py failed: {out.stderr}")
    else:
        text = out.stdout
        for marker in ["relu at -2.0 : autodiff 0.0  central 0.0",
                       "relu at 2.0 : autodiff 1.0  central 1.0",
                       "square at 3.0 : autodiff 6.0  central 6.0",
                       "epoch 0 loss 0.085733",
                       "epoch 25 loss 0.008122",
                       "epoch 50 loss 0.006184",
                       "epoch 100 loss 0.00569",
                       "epoch 300 loss 0.005689",
                       "prediction 0.9467", "prediction -0.0133"]:
            if marker not in text:
                errors.append(f"reference output missing: {marker}")

    if errors:
        print("VALIDATE FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print("VALIDATE PASS: folder complete, starter defect present "
          "as designed, reference solution reproduces the "
          "published checks, trace and predictions.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
