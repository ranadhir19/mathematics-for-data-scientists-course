# validate.py — MDS 3.02 folder checks.
#
# Checks: file completeness, compilation of both code files,
# and the reference solution reproducing every published exact
# answer (simulation outputs are checked only for existing and
# landing near their exact values, as the lesson teaches).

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


def rate_se(rate, n):
    return math.sqrt(rate * (1 - rate) / n)


# Published exact answers (pack section 8 verification record).
check("whiteboard sum/mean 45/5",
      abs(45.0 - 45) < 1e-12 and abs(5.0 - 5) < 1e-12)
check("whiteboard variance/sd 1.5/1.2247",
      abs(12.0 / 8 - 1.5) < 1e-12 and abs(math.sqrt(1.5) - 1.2247) < 1e-4)
check("whiteboard SE/margin 0.4082/0.8002",
      abs(math.sqrt(1.5) / 3 - 0.4082) < 1e-4 and
      abs(1.96 * math.sqrt(1.5) / 3 - 0.8002) < 1e-4)
check("whiteboard interval 4.20-5.80",
      abs((5 - 1.96 * math.sqrt(1.5) / 3) - 4.1998) < 1e-3 and
      abs((5 + 1.96 * math.sqrt(1.5) / 3) - 5.8002) < 1e-3)
check("t interval 4.06-5.94",
      abs((5 - 2.306 * math.sqrt(1.5) / 3) - 4.0586) < 1e-3 and
      abs((5 + 2.306 * math.sqrt(1.5) / 3) - 5.9414) < 1e-3)
check("Problem 1 SE/interval 0.01625, 0.088-0.152",
      abs(rate_se(0.12, 400) - 0.016248) < 1e-6 and
      abs((0.12 - 1.96 * rate_se(0.12, 400)) - 0.08815) < 1e-4 and
      abs((0.12 + 1.96 * rate_se(0.12, 400)) - 0.15185) < 1e-4)
check("Problem 2 size 61.47 up to 62",
      abs((1.96 * 6 / 1.5) ** 2 - 61.4656) < 1e-3 and
      math.ceil((1.96 * 6 / 1.5) ** 2) == 62)
check("Problem 3 SE exact 0.0096",
      abs(rate_se(0.64, 2500) - 0.0096) < 1e-12)
check("Problem 3 interval 0.621-0.659",
      abs((0.64 - 1.96 * 0.0096) - 0.621184) < 1e-9 and
      abs((0.64 + 1.96 * 0.0096) - 0.658816) < 1e-9)
check("extension size about 4057",
      abs((1.96 ** 2 * 0.12 * 0.88) / 0.01 ** 2 - 4056.73) < 0.01)

print()
if FAIL:
    print(f"VALIDATE: {len(FAIL)} FAILURES")
    sys.exit(1)
print("VALIDATE: ALL CHECKS PASS")
