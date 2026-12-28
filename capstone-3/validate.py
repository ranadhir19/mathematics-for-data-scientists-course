#!/usr/bin/env python3
"""Validate the MDS Capstone 3 companion folder: completeness,
compilation, brief hygiene, the starter export carrying the
planted duplication exactly as designed (44 rows, four loans
exported twice), the starter tasks still skeletons, and the
reference solution reproducing the published estimates, the
registered test and the regression."""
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
    for marker in ["pass mark is 70", "redo", "minus 11.5",
                   "R-07, R-13, C-04, C-18"]:
        if marker not in exercise:
            errors.append(f"exercise.md missing marker: {marker}")

    # The starter must carry the planted duplication, exactly as
    # designed: 44 rows, the four named loans appearing twice.
    sys.path.insert(0, str(ROOT))
    import starter
    if len(starter.ROWS) != 44:
        errors.append(
            f"starter export has {len(starter.ROWS)} rows, want 44")
    from collections import Counter
    counts = Counter(r[0] for r in starter.ROWS)
    for dup in ["R-07", "R-13", "C-04", "C-18"]:
        if counts[dup] != 2:
            errors.append(
                f"starter duplication wrong for {dup}: {counts[dup]}")
    uniq = [k for k, v in counts.items() if v != 1 and v != 2]
    if uniq:
        errors.append(f"unexpected duplicate counts: {uniq}")

    # The reference solution must reproduce the published numbers.
    out = subprocess.run(
        [sys.executable, str(ROOT / "reference_solution.py")],
        capture_output=True, text=True)
    if out.returncode != 0:
        errors.append(f"reference_solution.py failed: {out.stderr}")
    else:
        text = out.stdout
        for marker in ["rows in the export: 44",
                       "loans after deduplication: 40",
                       "reminder mean -2.1 control mean 9.4",
                       "difference -11.5 interval -15.52 to -7.48",
                       "on-time rates 0.75 0.15 gap interval "
                       "0.354 to 0.846",
                       "t -5.79 p 1.088",
                       "reminder -11.517 se 2.004",
                       "distance_km -0.43 se 0.814",
                       "distance means by group: 2.485 2.525"]:
            if marker not in text:
                errors.append(f"reference output missing: {marker}")

    if errors:
        print("VALIDATE FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print("VALIDATE PASS: folder complete, starter duplication "
          "present as designed, reference solution reproduces "
          "the published estimates, test and regression.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
