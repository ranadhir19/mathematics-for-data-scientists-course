#!/usr/bin/env python3
"""Validate the MDS 4.01 companion folder: completeness,
compilation, trace CSV integrity, starter skeletons, and the
reference solution reproducing every published exact answer."""
import csv
import pathlib
import py_compile
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = [
    "README.md",
    "exercise.md",
    "trace_a.csv",
    "trace_b.csv",
    "trace_c.csv",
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

    # Verify trace CSV row counts.
    for fname, expected in [("trace_a.csv", 4), ("trace_b.csv", 4), ("trace_c.csv", 21)]:
        with (ROOT / fname).open(newline="") as fh:
            rows = list(csv.DictReader(fh))
        if len(rows) != expected:
            errors.append(f"{fname} has {len(rows)} rows, expected {expected}")

    # Verify exercise.md markers.
    exercise = (ROOT / "exercise.md").read_text()
    for marker in ["pass mark is 70", "-1.4", "200 / 2 = 100", "0.98", "1.3296", "7.1312"]:
        if marker not in exercise:
            errors.append(f"exercise.md missing marker: {marker}")

    # Run reference_solution.py and check all published numbers.
    out = subprocess.run(
        [sys.executable, str(ROOT / "reference_solution.py")],
        capture_output=True, text=True,
    )
    if out.returncode != 0:
        errors.append(f"reference_solution.py failed: {out.stderr}")
    else:
        text = out.stdout
        for marker in [
            "bowl 0 [2.0, 1.0] 8.0",
            "bowl 1 [1.6, 0.2] 2.72",
            "bowl 2 [1.28, 0.04] 1.6448",
            "greedy 0 8.0",
            "greedy 1 8.48",
            "greedy 2 15.4688",
            "gd 2.6112 0.018494",
            "momentum 8.037 0.002301",
            "adam 1.3605 0.005432",
            "trace_a factor -1.4 points [3.0, -4.2, 5.88, -8.232] losses [9.0, 17.64, 34.5744, 67.7658]",
            "trace_b ratio 100.0 steep_factor 0.2 shallow_factor 0.992",
            "trace_b step 10 x 4.6141 y 0.0000 loss 21.2899",
            "trace_b step 50 x 3.3462 y 0.0000 loss 11.1971",
            "trace_b step 100 x 2.2394 y 0.0000 loss 5.0150",
            "trace_c factor 0.9800 step20 x 1.3296 loss 7.1312",
            "steps99_lr0.1 21",
        ]:
            if marker not in text:
                errors.append(f"reference output missing: {marker}")

    if errors:
        print("VALIDATE FAIL")
        for e in errors:
            print(" -", e)
        return 1

    print("VALIDATE PASS: mds-4.01 folder complete, trace CSVs verified, "
          "reference solution reproduces all published bowl, optimiser "
          "and trace-diagnosis values.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
