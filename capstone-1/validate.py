#!/usr/bin/env python3
"""Validator for the MDS Capstone 1 companion material."""
import py_compile, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/mathematics-for-data-scientists-course"
REQUIRED = ["README.md", "exercise.md", "starter.py", "reference_solution.py"]
EXPECTED = ["[ 4.  3. -1.]", "165.5", "[5. 4. 2.]", "30.0"]
def main():
    errors = []
    for rel in REQUIRED:
        p = HERE / rel
        if not p.exists(): errors.append(f"missing: capstone-1/{rel}")
        elif p.stat().st_size == 0: errors.append(f"empty: capstone-1/{rel}")
    readme = (HERE / "README.md").read_text(encoding="utf-8") if (HERE / "README.md").exists() else ""
    if REPO_URL not in readme: errors.append("repo URL not found in capstone-1/README.md")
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
            # numeric checks for condition numbers and shares
            import numpy as np
            staff=np.array([0.,1.,2.,3.,4.,5.]); rain=np.array([1.,0.,2.,1.,0.,2.]); trays=np.array([1.,7.,10.,14.,16.,15.])
            A=np.column_stack([np.ones(6),staff,rain])
            if abs(np.linalg.cond(A)-6.9895)>0.01: errors.append("cond A mismatch")
            if abs(np.linalg.cond(A.T@A)-48.8535)>0.05: errors.append("cond Gram mismatch")
            beta=np.linalg.solve(A.T@A,A.T@trays); resid=trays-A@beta
            if not np.allclose(beta,[4,3,-1]): errors.append("fit mismatch")
            if not np.allclose(resid,[-2,0,2,2,0,-2],atol=1e-8): errors.append("resid mismatch")
            if abs(float((resid**2).sum())-16.0)>1e-8: errors.append("SSE mismatch")
    if errors:
        for e in errors: print("FAIL:", e)
        return 1
    print("validate.py: OK — required files non-empty, Python artefacts compile, repo URL correct, reference solution prints the capstone verified numbers")
    return 0
if __name__ == "__main__": sys.exit(main())
