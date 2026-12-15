#!/usr/bin/env python3
"""Validator for the MDS 1.01 companion material.

Checks: required files present and non-empty; the repo URL appears in
the README; the Python artefacts compile; and the reference solution
prints exactly the numbers the lessons teach (the pack's verified
list). Run from anywhere: python3 validate.py
"""
import py_compile, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/mathematics-for-data-scientists-course"
REQUIRED = ["README.md", "exercise.md", "starter.py", "reference_solution.py"]
EXPECTED_LINES = [
    "(4, 2)",
    "[ 14 325]",
    "[ 3.5  81.25]",
    "15",
    "[11 10]",
    "[[5 4]",
    " [1 2]]",
    "[[3 6]",
    " [1 4]]",
    "[12 34 56]",
    "17",
    "[6. 4.]",
]

def main():
    errors = []
    for rel in REQUIRED:
        p = HERE / rel
        if not p.exists():
            errors.append(f"missing: mds-1.01/{rel}")
        elif p.stat().st_size == 0:
            errors.append(f"empty: mds-1.01/{rel}")
    readme = (HERE / "README.md").read_text(encoding="utf-8") if (HERE / "README.md").exists() else ""
    if REPO_URL not in readme:
        errors.append("repo URL not found in mds-1.01/README.md")
    for py in HERE.glob("*.py"):
        if py.name == "validate.py":
            continue
        try:
            py_compile.compile(str(py), doraise=True)
        except Exception as e:
            errors.append(f"compile failed {py.name}: {e}")
    if not errors:
        r = subprocess.run([sys.executable, str(HERE / "reference_solution.py")],
                           capture_output=True, text=True)
        if r.returncode != 0:
            errors.append(f"reference_solution.py exited {r.returncode}: {r.stderr.strip()[:200]}")
        else:
            out = r.stdout
            for line in EXPECTED_LINES:
                if line not in out:
                    errors.append(f"reference output missing line: {line!r}")
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("validate.py: OK — required files non-empty, Python artefacts compile, repo URL correct, reference solution prints the lessons' verified numbers")
    return 0

if __name__ == "__main__":
    sys.exit(main())
