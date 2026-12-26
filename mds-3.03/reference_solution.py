# MDS 3.03 reference solution.
#
# Part 1: the coding session's code (Part 3) as published —
# the whiteboard regression rebuilt and read as inference,
# then significance manufactured from pure noise and the
# Bonferroni repair, priced.
# Part 2: the tutorial memo's priced corrections.
# Every published number is reproduced; validate.py checks
# them all. Simulation outputs land near their exact values,
# as the lesson teaches — never exactly on them.

import numpy as np
from scipy import stats

# =====================================================================
# Part 1 — the coding session
# =====================================================================

# --- The whiteboard regression, rebuilt and read as inference --
sessions = np.array([0, 1, 2, 3, 4], dtype=float)
tasks = np.array([2, 4, 5, 7, 9], dtype=float)
n = len(sessions)
design = np.column_stack([np.ones(n), sessions])
coef, *_ = np.linalg.lstsq(design, tasks, rcond=None)
resid = tasks - design @ coef
s2 = resid @ resid / (n - 2)                    # 0.1
cov = s2 * np.linalg.inv(design.T @ design)
ses = np.sqrt(np.diag(cov))                     # about 0.245, 0.1
t_stats = coef / ses                            # about 8.16, 17.0
p_vals = 2 * (1 - stats.t.cdf(np.abs(t_stats), df=n - 2))
crit = stats.t.ppf(0.975, df=n - 2)             # about 3.182
print(coef)          # 2.0 and 1.7
print(ses, t_stats)  # slope se exactly 0.1, t exactly 17
print(p_vals)        # slope p near 0.00044
print(coef[1] - crit * ses[1], coef[1] + crit * ses[1])
# slope interval near 1.382 to 2.018
print(coef[0] - crit * ses[0], coef[0] + crit * ses[0])
# intercept interval near 1.220 to 2.780

# --- Multiple comparisons: significance from pure noise -------
rng = np.random.default_rng(11)
reps, m, size = 10_000, 20, 30
data = rng.normal(0, 1, size=(reps, m, size))   # every feature null
means = data.mean(axis=2)
sds = data.std(axis=2, ddof=1)
t_all = means / (sds / np.sqrt(size))
p_all = 2 * (1 - stats.t.cdf(np.abs(t_all), df=size - 1))
print(np.mean(np.any(p_all < 0.05, axis=1)))        # near 0.648
print(np.mean((p_all < 0.05).sum(axis=1)))          # near 1.01
print(np.mean(np.any(p_all < 0.05 / m, axis=1)))    # near 0.049
print(1 - 0.95 ** m)                                # 0.6415, theory

# =====================================================================
# Part 2 — the tutorial memo's priced corrections
# =====================================================================

# Claim 2 — the unreported siblings. Twenty tests at the five
# percent level: the family-wise false-positive chance is one
# minus zero point nine five to the twentieth power, about
# sixty-four percent, with about one false winner expected per
# family of twenty innocent tests. The Bonferroni per-test
# level is five percent over twenty, exactly 0.0025 — and the
# memo's headline p-value of 0.04 does not clear it.
family_wise = 1 - 0.95 ** 20
corrected_level = 0.05 / 20
print("family-wise chance:", family_wise)        # about 0.6415
print("corrected per-test level:", corrected_level)   # 0.0025
print("headline p clears the corrected bar:", 0.04 < corrected_level)
# False — the winning feature is a lead for a pre-registered
# follow-up, not a finding.

# Claim 3 — the proof of nothing. The memo's own interval,
# minus zero point eight to plus three point two minutes, is
# the honest summary: it covers a small loss and a three-minute
# gain alike, so the study cannot distinguish them. No
# computation repairs this; only a larger pre-sized study can.
print("claim 3 interval width:", 3.2 - (-0.8))   # 4.0 minutes wide

# Claims 1, 4, 5 and 6 carry no numerical correction — their
# honest replacement sentences are in exercise.md. Claim 1
# misreads what a p-value prices; claim 4 prices association
# under self-selection, not causation; claim 5's stopped
# collection is a design failure no sample size repairs;
# claim 6 sells significance as importance for an effect of
# zero point two percentage points, below the memo's own
# one-point threshold for release-note claims.
