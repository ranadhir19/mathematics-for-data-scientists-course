#!/usr/bin/env python3
"""Validator for the MDS 2.02 companion material."""
import py_compile, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/mathematics-for-data-scientists-course"
REQUIRED = ["README.md", "exercise.md", "starter.py", "reference_solution.py"]
EXPECTED = ["3.0 9.0 18.0", "9.0 18.0", "18.4", "18.0", "2.0 9.0", "-24.0",
            "8.0 20.0 392.0", "40.0 79.0 474.0", "12.0", "14.0",
            "5.0 6.0 31.0", "13.0 12.0"]
def main():
    errors = []
    for rel in REQUIRED:
        p = HERE / rel
        if not p.exists(): errors.append(f"missing: mds-2.02/{rel}")
        elif p.stat().st_size == 0: errors.append(f"empty: mds-2.02/{rel}")
    readme = (HERE / "README.md").read_text(encoding="utf-8") if (HERE / "README.md").exists() else ""
    if REPO_URL not in readme: errors.append("repo URL not found in mds-2.02/README.md")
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
            u = 3.0 ** 2 - 1; v = 2 * u + 4; loss1 = v ** 2 - u
            if (u, v, loss1) != (8.0, 20.0, 392.0): errors.append("Task 1 forward mismatch")
            dl_dv = 2 * v; dl_du = dl_dv * 2 - 1; dl_dx = dl_du * 2 * 3.0
            if (dl_dv, dl_du, dl_dx) != (40.0, 79.0, 474.0): errors.append("Task 1 gradient mismatch")
            if 2.0 ** 3 + 2 * 2.0 != 12.0: errors.append("Task 2 value mismatch")
            if 3 * 2.0 ** 2 + 2 != 14.0: errors.append("Task 2 gradient mismatch")
            p_ = 2.0 + 3.0; q_ = 2.0 * 3.0
            if p_ ** 2 + q_ != 31.0: errors.append("Task 3 loss mismatch")
            if (2 * p_ + 3.0, 2 * p_ + 2.0) != (13.0, 12.0): errors.append("Task 3 gradient mismatch")
        s = subprocess.run([sys.executable, str(HERE / "starter.py")], capture_output=True, text=True)
        if s.returncode != 0: errors.append(f"starter.py exited {s.returncode}: {s.stderr.strip()[:300]}")
        elif "3.0 9.0 18.0" not in s.stdout: errors.append("starter composition output missing")
    if errors:
        for e in errors: print("FAIL:", e)
        return 1
    print("validate.py: OK — required files non-empty, Python artefacts compile, repo URL correct, cured rubric present, reference solution prints the topic verified numbers")
    return 0
if __name__ == "__main__": sys.exit(main())
