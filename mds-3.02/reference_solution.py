# MDS 3.02 reference solution.
#
# Part 1: the coding session's code (Part 3) as published —
# the sampling distribution watched, the coverage audit, and
# the bootstrap on the whiteboard's nine waits.
# Part 2: the whiteboard interval by hand, in code.
# Part 3: the three tutorial problems and the extension.
# Every published number is reproduced; validate.py checks
# them all. Simulation outputs land near their exact values,
# as the lesson teaches — never exactly on them.

import math

import numpy as np

# =====================================================================
# Part 1 — the coding session
# =====================================================================

rng = np.random.default_rng(7)

# --- The sampling distribution, watched ------------------------
# Fictional filling machine: true mean 50, true sd 10 (known here
# only because we built the world; real work estimates both).
for n in (25, 100):
    means = rng.normal(50, 10, size=(20_000, n)).mean(axis=1)
    print(n, means.mean(), means.std(ddof=1), 10 / np.sqrt(n))
    # near 50; sd near 2.0 for n=25 and near 1.0 for n=100

# --- Coverage audit: does the interval keep its promise? ------
reps, n = 10_000, 25
samples = rng.normal(50, 10, size=(reps, n))
means = samples.mean(axis=1)
ses = samples.std(axis=1, ddof=1) / np.sqrt(n)
cover_z = np.mean(np.abs(means - 50) <= 1.96 * ses)
cover_t = np.mean(np.abs(means - 50) <= 2.064 * ses)
print(cover_z, cover_t)   # near 0.938 and near 0.949

# --- The bootstrap on the whiteboard's nine waits --------------
waits = np.array([4, 6, 5, 7, 3, 6, 5, 4, 5], dtype=float)
boots = rng.choice(waits, size=(10_000, 9)).mean(axis=1)
print(boots.std(ddof=1))                       # near 0.385
print(np.percentile(boots, [2.5, 97.5]))       # near 4.22 and 5.78

# =====================================================================
# Part 2 — the whiteboard interval, by hand in code
# =====================================================================

# Nine fictional cafe waits: sum 45, mean exactly 5.
# Squared deviations sum to 12; divided by 8 (n - 1, because the
# mean itself was estimated from the same nine numbers) the
# sample variance is exactly 1.5.
print(waits.sum(), waits.mean())               # 45.0 5.0
print(((waits - 5) ** 2).sum(), waits.var(ddof=1))  # 12.0 1.5
sd = waits.std(ddof=1)
se = sd / math.sqrt(9)
print(sd, se)                                  # about 1.2247, 0.4082
print(5 - 1.96 * se, 5 + 1.96 * se)            # about 4.20 to 5.80
print(5 - 2.306 * se, 5 + 2.306 * se)          # t-widened: 4.06 to 5.94

# =====================================================================
# Part 3 — the tutorial problems
# =====================================================================


def rate_interval(rate, n, multiplier=1.96):
    se_r = math.sqrt(rate * (1 - rate) / n)
    margin = multiplier * se_r
    return se_r, margin, rate - margin, rate + margin


# Problem 1 — the checkout claim.
# SE = sqrt(0.12 * 0.88 / 400) = sqrt(0.000264) about 0.01625;
# margin about 0.0318; interval about 0.088 to 0.152. The
# interval reaches down to about nine percent, so the claim of
# at least fifteen percent is forbidden: an "at least" claim is
# a claim about the lower end.
print("Problem 1:", rate_interval(0.12, 400))

# Problem 2 — the sample size.
# (1.96 * 6 / 1.5) squared is about 61.47, rounded UP to 62:
# rounding down buys a margin wider than the one tolerated.
# The number is fixed before collection, because stopping when
# the interval looks narrow enough breaks the coverage promise.
print("Problem 2:", math.ceil((1.96 * 6 / 1.5) ** 2))   # 62

# Problem 3 — the trap.
# SE = sqrt(0.64 * 0.36 / 2500) is exactly 0.0096; margin about
# 0.0188; interval about 0.621 to 0.659. The interval honestly
# prices sampling noise around the readers' opinion — and says
# nothing about the customers', because self-selected readers
# are not a random sample of the customer base.
print("Problem 3:", rate_interval(0.64, 2500))

# Extension — the sample size at which an observed rate of
# exactly 0.12 would carry a margin of one percentage point:
# 0.1056 multiplied by 196 squared, about 4,057 checkouts —
# roughly ten times the sample the team actually has.
print("Extension:", (1.96 ** 2 * 0.12 * 0.88) / 0.01 ** 2)
