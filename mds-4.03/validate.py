#!/usr/bin/env python3
"""Validate the MDS 4.03 companion folder: completeness,
compilation, brief hygiene, and the reference solution reproducing
every published entropy, cross-entropy, KL, mutual information,
classifier-charge, tutorial and perplexity exact answer."""
import pathlib
import py_compile
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REQUIRED = [
    "README.md",
    "exercise.md",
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

    exercise = (ROOT / "exercise.md").read_text()
    for marker in ["pass mark is 70", "0.00596", "0.0877", "0.0817", "81.7", "2.45", "2.47", "2.68"]:
        if marker not in exercise:
            errors.append(f"exercise.md missing marker: {marker}")

    out = subprocess.run(
        [sys.executable, str(ROOT / "reference_solution.py")],
        capture_output=True, text=True,
    )
    if out.returncode != 0:
        errors.append(f"reference_solution.py failed: {out.stderr}")
    else:
        text = out.stdout
        for marker in [
            "source entropy bits 1.75",
            "uniform entropy bits 2.0",
            "world entropy bits 0.7219",
            "cross-entropy bits 1.0",
            "kl world to lazy bits 0.2781",
            "kl lazy to world bits 0.3219",
            "mutual information bits 0.531",
            "early [0.6931, 0.9163, 0.5108, 1.204] mean nats 0.8311",
            "late [0.2231, 0.5108, 0.1054, 0.9163] mean nats 0.4389",
            "fall nats 0.3922 late worst nats 0.9163",
            "truth entropy nats 0.8979",
            "kl nats 0.00596 kl bits 0.0086 ce nats 0.9039",
            "kl nats 0.0877 kl bits 0.1265 ce nats 0.9856",
            "diff b_minus_a nats_per_obs 0.0817 nats_per_1000_obs 81.7",
            "perplexity truth 2.45 model_a 2.47 model_b 2.68",
        ]:
            if marker not in text:
                errors.append(f"reference output missing: {marker}")

    if errors:
        print("VALIDATE FAIL")
        for e in errors:
            print(" -", e)
        return 1

    print("VALIDATE PASS: mds-4.03 folder complete, reference solution "
          "reproduces all published entropy, cross-entropy, KL, mutual "
          "information, classifier, tutorial and perplexity values.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
