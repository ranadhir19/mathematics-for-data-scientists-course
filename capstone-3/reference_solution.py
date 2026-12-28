import numpy as np
from scipy import stats

# ---- The provided data: fictional tool-lending library ---------
# (loan_id, reminder 1/0, minutes late [negative = early], km)
ROWS = [
    ("R-01", 1, -10, 2.7), ("R-02", 1, -5, 0.6),
    ("R-03", 1, 0, 2.2), ("R-04", 1, -2, 1.4),
    ("R-05", 1, 3, 1.8), ("R-06", 1, -8, 3.9),
    ("R-07", 1, -1, 2.9), ("R-08", 1, 0, 4.5),
    ("R-09", 1, 5, 1.0), ("R-10", 1, -4, 3.5),
    ("R-11", 1, -6, 4.4), ("R-12", 1, 2, 3.0),
    ("R-13", 1, -3, 1.9), ("R-14", 1, 0, 1.0),
    ("R-15", 1, -7, 0.5), ("R-16", 1, 1, 3.5),
    ("R-17", 1, -2, 3.9), ("R-18", 1, -9, 3.4),
    ("R-19", 1, 0, 2.3), ("R-20", 1, 4, 1.3),
    ("C-01", 0, 5, 0.4), ("C-02", 0, 12, 0.8),
    ("C-03", 0, 0, 4.1), ("C-04", 0, 8, 4.4),
    ("C-05", 0, 20, 2.6), ("C-06", 0, -2, 3.9),
    ("C-07", 0, 15, 2.8), ("C-08", 0, 3, 1.4),
    ("C-09", 0, 9, 4.3), ("C-10", 0, 25, 3.1),
    ("C-11", 0, 6, 1.1), ("C-12", 0, 11, 1.1),
    ("C-13", 0, -1, 2.1), ("C-14", 0, 18, 3.4),
    ("C-15", 0, 4, 1.9), ("C-16", 0, 7, 2.3),
    ("C-17", 0, 14, 3.5), ("C-18", 0, 2, 3.8),
    ("C-19", 0, 10, 1.2), ("C-20", 0, 22, 2.3),
    # The export defect: four loans exported a second time.
    ("R-07", 1, -1, 2.9), ("R-13", 1, -3, 1.9),
    ("C-04", 0, 8, 4.4), ("C-18", 0, 2, 3.8),
]
print("rows in the export:", len(ROWS))              # 44

# ---- Cleaning: one row per loan --------------------------------
seen, loans = set(), []
for row in ROWS:
    if row[0] not in seen:
        seen.add(row[0])
        loans.append(row)
print("loans after deduplication:", len(loans))      # 40
rem = np.array([r[2] for r in loans if r[1] == 1], dtype=float)
ctl = np.array([r[2] for r in loans if r[1] == 0], dtype=float)

# ---- Estimates, each with its interval --------------------------
diff = rem.mean() - ctl.mean()
sp = np.sqrt((19 * rem.var(ddof=1) + 19 * ctl.var(ddof=1)) / 38)
se_diff = sp * np.sqrt(1 / 20 + 1 / 20)
crit = stats.t.ppf(0.975, df=38)
print("reminder mean", rem.mean(), "control mean", ctl.mean())
print("difference", diff, "interval",
      round(diff - crit * se_diff, 2), "to",
      round(diff + crit * se_diff, 2))
p_rem = np.mean(rem <= 0)
p_ctl = np.mean(ctl <= 0)
se_prop = np.sqrt(p_rem * (1 - p_rem) / 20 + p_ctl * (1 - p_ctl) / 20)
print("on-time rates", p_rem, p_ctl, "gap interval",
      round(p_rem - p_ctl - 1.96 * se_prop, 3), "to",
      round(p_rem - p_ctl + 1.96 * se_prop, 3))

# ---- The pre-registered test ------------------------------------
# Registered before the outcome column was opened: null of equal
# group means, pooled two-sample t, two-sided, level 0.05,
# sample size fixed at 20 loans per group.
t_stat, p_val = stats.ttest_ind(rem, ctl, equal_var=True)
print("t", round(t_stat, 2), "p", p_val)   # about -5.79, near 1e-6

# ---- Regression read as inference --------------------------------
y = np.array([r[2] for r in loans], dtype=float)
x_rem = np.array([r[1] for r in loans], dtype=float)
x_km = np.array([r[3] for r in loans], dtype=float)
design = np.column_stack([np.ones(40), x_rem, x_km])
coef, *_ = np.linalg.lstsq(design, y, rcond=None)
resid = y - design @ coef
s2 = resid @ resid / (40 - 3)
ses = np.sqrt(np.diag(s2 * np.linalg.inv(design.T @ design)))
crit37 = stats.t.ppf(0.975, df=37)
for name, c, s in zip(["intercept", "reminder", "distance_km"],
                      coef, ses):
    print(name, round(c, 3), "se", round(s, 3),
          "interval", round(c - crit37 * s, 2), "to",
          round(c + crit37 * s, 2))
print("distance means by group:",
      round(x_km[x_rem == 1].mean(), 3),
      round(x_km[x_rem == 0].mean(), 3))
# The adjusted reminder effect (about -11.52) matches the raw
# difference (about -11.5) because distance was balanced; the
# distance interval covers zero, so this study does not show
# that distance mattered. Both sentences go in the report.
