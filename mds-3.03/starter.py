# MDS 3.03 starter code.
#
# Two halves. First, the coding session's code (Part 3) — the
# whiteboard regression rebuilt and read as inference, and the
# multiple-comparisons simulation — with the memo's inputs left
# blank at the end. Second, the review template for the
# tutorial's fictional memo: for each of the six claims, all
# four lines are required — claim, rule broken, priced
# correction where one exists, honest replacement sentence.
# A spotted overclaim with no honest replacement sentence
# earns half its marks.
#
# Worked the topic's pattern:
#   1. Price every claim by hand first.
#   2. Only then run the code and check the two agree.
#   3. Write the sentence the arithmetic permits.

import numpy as np
from scipy import stats

# --- The whiteboard regression, rebuilt -------------------------
# Five fictional trainees: sessions 0 to 4, tasks completed
# 2, 4, 5, 7, 9. Fill in the design, fit, and read the fit as
# inference: standard errors, t statistics, p-values, intervals.
sessions = np.array([0, 1, 2, 3, 4], dtype=float)
tasks = np.array([2, 4, 5, 7, 9], dtype=float)
n = len(sessions)
design = ...                      # a column of ones beside sessions
coef, *_ = np.linalg.lstsq(design, tasks, rcond=None)
resid = tasks - design @ coef
s2 = ...                          # squared residuals over (n - 2)
cov = s2 * np.linalg.inv(design.T @ design)
ses = np.sqrt(np.diag(cov))
t_stats = coef / ses
p_vals = 2 * (1 - stats.t.cdf(np.abs(t_stats), df=n - 2))
crit = stats.t.ppf(0.975, df=n - 2)
print(coef, ses, t_stats, p_vals)

# --- Multiple comparisons: significance from pure noise ---------
# Ten thousand fictional quarters, twenty useless features each.
# Fill in the family size and the level, then price the repair.
rng = np.random.default_rng(11)
reps, m, size = 10_000, ..., 30
data = rng.normal(0, 1, size=(reps, m, size))   # every feature null
means = data.mean(axis=2)
sds = data.std(axis=2, ddof=1)
t_all = means / (sds / np.sqrt(size))
p_all = 2 * (1 - stats.t.cdf(np.abs(t_all), df=size - 1))
level = ...
print(np.mean(np.any(p_all < level, axis=1)))         # family-wise rate
print(np.mean((p_all < level).sum(axis=1)))           # false winners
print(np.mean(np.any(p_all < level / m, axis=1)))     # corrected rate
print(1 - (1 - level) ** m)                           # theory

# --- The memo review ---------------------------------------------
# The memo's own numbers, left blank: fill them in from the
# memo in exercise.md, then price the two corrections that
# exist in numbers.
memo_family_size = ...        # how many features were examined?
memo_p_value = ...            # the headline test's p-value
family_wise = 1 - (1 - 0.05) ** memo_family_size
corrected_level = 0.05 / memo_family_size
print("family-wise chance:", family_wise)
print("corrected per-test level:", corrected_level)
print("headline p clears the corrected bar:", memo_p_value < corrected_level)

# Review template — one block per claim, all four lines each:
#
# Claim 1: ____________________
#   rule broken: ____________________
#   priced correction: ____________________
#   honest replacement sentence: ____________________
# Claim 2: ____________________
#   rule broken: ____________________
#   priced correction: ____________________
#   honest replacement sentence: ____________________
# Claim 3: ____________________
#   rule broken: ____________________
#   priced correction: ____________________
#   honest replacement sentence: ____________________
# Claim 4: ____________________
#   rule broken: ____________________
#   priced correction: ____________________
#   honest replacement sentence: ____________________
# Claim 5: ____________________
#   rule broken: ____________________
#   priced correction: ____________________
#   honest replacement sentence: ____________________
# Claim 6: ____________________
#   rule broken: ____________________
#   priced correction: ____________________
#   honest replacement sentence: ____________________
