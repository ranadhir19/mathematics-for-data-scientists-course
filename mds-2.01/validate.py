#!/usr/bin/env python3
"""Validator for the MDS 2.01 companion material."""
import py_compile, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/mathematics-for-data-scientists-course"
REQUIRED = ["README.md", "exercise.md", "starter.py", "reference_solution.py"]
EXPECTED = ["4.0", "[3. 4.]", "5.0", "[0.7 0.6]", "1.91", "10.0", "[ 4. 13.]", "-9.0", "2.2", "1.8"]
def main():
    errors = []
    for rel in REQUIRED:
        p = HERE / rel
        if not p.exists(): errors.append(f"missing: mds-2.01/{rel}")
        elif p.stat().st_size == 0: errors.append(f"empty: mds-2.01/{rel}")
    readme = (HERE / "README.md").read_text(encoding="utf-8") if (HERE / "README.md").exists() else ""
    if REPO_URL not in readme: errors.append("repo URL not found in mds-2.01/README.md")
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
            import numpy as np
            def h(x, y): return x ** 2 + 2 * y ** 2 + x
            if h(1., 1.) != 4.0: errors.append("h(1,1) mismatch")
            if not np.allclose([2 * 1 + 1, 4 * 1], [3, 4]): errors.append("gradient mismatch")
            if abs(np.linalg.det(np.array([[4., 1.], [3., 2.]])) - 5.0) > 1e-9: errors.append("Jacobian det mismatch")
            if abs(np.linalg.det(np.array([[1., 2.], [4., -1.]])) + 9.0) > 1e-9: errors.append("Task 2 det mismatch")
    if errors:
        for e in errors: print("FAIL:", e)
        return 1
    print("validate.py: OK — required files non-empty, Python artefacts compile, repo URL correct, cured rubric present, reference solution prints the topic verified numbers")
    return 0
if __name__ == "__main__": sys.exit(main())
