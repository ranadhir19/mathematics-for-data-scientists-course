#!/usr/bin/env python3
"""Validator for the MDS 2.03 companion material."""
import py_compile, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/mathematics-for-data-scientists-course"
REQUIRED = ["README.md", "exercise.md", "starter.py", "reference_solution.py"]
EXPECTED = ["2.76393202", "7.23606798", "0.276393", "10.0",
            "3.52786405", "12.47213595", "90.0", "65.7", "53.144999",
            "0.96", "0.5104", "-0.010304", "6.050060"]
def main():
    errors = []
    for rel in REQUIRED:
        p = HERE / rel
        if not p.exists(): errors.append(f"missing: mds-2.03/{rel}")
        elif p.stat().st_size == 0: errors.append(f"empty: mds-2.03/{rel}")
    readme = (HERE / "README.md").read_text(encoding="utf-8") if (HERE / "README.md").exists() else ""
    if REPO_URL not in readme: errors.append("repo URL not found in mds-2.03/README.md")
    exercise = (HERE / "exercise.md").read_text(encoding="utf-8") if (HERE / "exercise.md").exists() else ""
    if "pass mark is 70 of 100" not in exercise: errors.append("cured pass-mark/redo block missing in exercise.md")
    for py in HERE.glob("*.py"):
        if py.name == "validate.py": continue
        try: py_compile.compile(str(py), doraise=True)
        except Exception as e: errors.append(f"compile failed {py.name}: {e}")
    if not errors:
        r = subprocess.run([sys.executable, str(HERE / "reference_solution.py")], capture_output=True, text=True)
        if r.returncode != 0: errors.append(f"reference_solution.py exited {r.returncode}: {r.stderr.strip()[:300]}")
        else:
            for line in EXPECTED:
                if line not in r.stdout: errors.append(f"reference output missing: {line!r}")
            # Independent recomputation of the tutorial answers
            import numpy as np
            if list(np.linalg.eigvalsh(np.array([[4.0, 2.0], [2.0, 6.0]])).round(8)) != [2.76393202, 7.23606798]:
                errors.append("tilted bowl eigenvalues mismatch")
            p = np.array([9.0, 1.0])
            for _ in range(5):
                p = p - 0.05 * np.array([2 * p[0], 18 * p[1]])
            if not (abs(p[0] - 5.31441) < 1e-9 and abs(p[1] - 0.00001) < 1e-9):
                errors.append("Surface 1 final point mismatch")
            y = 10 * 0.99 ** 50
            if abs(y - 6.05006067) > 1e-6: errors.append("Surface 3 y50 mismatch")
        s = subprocess.run([sys.executable, str(HERE / "starter.py")], capture_output=True, text=True)
        if s.returncode != 0: errors.append(f"starter.py exited {s.returncode}: {s.stderr.strip()[:300]}")
        elif "2.76393202" not in s.stdout: errors.append("starter eigenvalues output missing")
    if errors:
        for e in errors: print("FAIL:", e)
        return 1
    print("validate.py: OK — required files non-empty, Python artefacts compile, repo URL correct, cured rubric present, reference solution prints the topic verified numbers")
    return 0
if __name__ == "__main__": sys.exit(main())
