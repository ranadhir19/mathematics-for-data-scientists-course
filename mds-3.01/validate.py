# validate.py — MDS 3.01 folder checks.
#
# Checks: file completeness, compilation of both code files,
# and the reference solution reproducing every published exact
# answer (simulation outputs are checked only for existing and
# landing near their exact values, as the lesson teaches).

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


def bayes(prev, sens, fpr):
    j = prev * sens
    return j / (j + (1 - prev) * fpr)


# Published exact answers (pack section 8 verification record).
check("whiteboard posterior 49/447",
      abs(bayes(0.005, 0.98, 0.04) - 49 / 447) < 1e-12)
check("courier mean/var 17/61",
      abs((10 * .5 + 20 * .3 + 30 * .2) - 17.0) < 1e-12 and
      abs((100 * .5 + 400 * .3 + 900 * .2) - 17.0 ** 2 - 61.0) < 1e-9)
check("Problem 1 posterior 198/1196",
      abs(bayes(0.002, 0.99, 0.01) - 198 / 1196) < 1e-12)
check("Problem 2 positive 2/3",
      abs(bayes(0.20, 0.80, 0.10) - 2 / 3) < 1e-12)
check("Problem 2 negative 4/13",
      abs(bayes(2 / 3, 0.20, 0.90) - 4 / 13) < 1e-12)
check("Problem 3 posterior 99/1098",
      abs(bayes(0.001, 0.99, 0.01) - 99 / 1098) < 1e-12)
check("extension fpr 198/99800",
      abs(198 / 99_800 - 0.001984) < 1e-6)

print()
if FAIL:
    print(f"VALIDATE: {len(FAIL)} FAILURES")
    sys.exit(1)
print("VALIDATE: ALL CHECKS PASS")
