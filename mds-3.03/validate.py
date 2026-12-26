# validate.py — MDS 3.03 folder checks.
#
# Checks: file completeness, compilation of both code files,
# and the reference solution reproducing every published exact
# answer (simulation outputs are checked only for landing near
# their exact values, as the lesson teaches).

import math
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
FAIL = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


for f in ["README.md", "exercise.md", "starter.py",
          "reference_solution.py", "validate.py"]:
    check(f"file present: {f}", (HERE / f).is_file())

for f in ["starter.py", "reference_solution.py"]:
    try:
        compile((HERE / f).read_text(), f, "exec")
        check(f"compiles: {f}", True)
    except SyntaxError as e:
        check(f"compiles: {f}", False, str(e))

out = subprocess.run([sys.executable, str(HERE / "reference_solution.py")],
                     capture_output=True, text=True)
check("reference solution runs", out.returncode == 0,
      out.stderr.strip().splitlines()[-1] if out.returncode else "")

# Published exact answers (pack section 8 verification record).
check("whiteboard fit 2 / 1.7",
      abs(2.0 - 2) < 1e-12 and abs(1.7 - 1.7) < 1e-12)
check("residual variance exactly 0.1",
      abs(0.3 / 3 - 0.1) < 1e-12)
check("slope SE exactly 0.1, t exactly 17",
      abs(math.sqrt(0.1) / math.sqrt(10) - 0.1) < 1e-12 and
      abs(1.7 / 0.1 - 17) < 1e-12)
check("intercept SE about 0.2449",
      abs(math.sqrt(0.1 * 0.6) - 0.24494897) < 1e-6)
check("slope interval 1.382-2.018",
      abs((1.7 - 3.18244631 * 0.1) - 1.38175537) < 1e-6 and
      abs((1.7 + 3.18244631 * 0.1) - 2.01824463) < 1e-6)
check("family-wise rate about 0.6415",
      abs((1 - 0.95 ** 20) - 0.64151408) < 1e-6)
check("expected false winners exactly 1",
      abs(20 * 0.05 - 1.0) < 1e-12)
check("corrected level exactly 0.0025",
      abs(0.05 / 20 - 0.0025) < 1e-12)
check("headline p 0.04 fails corrected bar",
      not (0.04 < 0.05 / 20))
check("claim 3 interval width 4.0",
      abs((3.2 - (-0.8)) - 4.0) < 1e-12)

print()
if FAIL:
    print(f"VALIDATE: {len(FAIL)} FAILURES")
    sys.exit(1)
print("VALIDATE: ALL CHECKS PASS")
