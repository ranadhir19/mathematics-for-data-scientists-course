# MDS 3.01 reference solution.
#
# Part 1: the coding session's code (Part 3) as published —
# the working distributions, and the whiteboard posterior
# computed exactly and reproduced by simulation.
# Part 2: the three tutorial problems and the extension.
# Every published number is reproduced; validate.py checks
# them all.

import numpy as np

# =====================================================================
# Part 1 — the coding session
# =====================================================================

rng = np.random.default_rng(7)

# --- The working distributions ---------------------------------
# Bernoulli: one yes-or-no trial, click probability 0.2.
# Expectation 0.2, variance 0.2 * 0.8 = 0.16.
# Binomial: the count over 10 such trials.
# Expectation 2, variance 1.6.
print(10 * 0.2, 10 * 0.2 * 0.8)          # 2.0 1.6

# Poisson: arrivals at a fictional help desk, 4 per hour.
# P(no arrival in an hour) = exp(-4) ~ 0.0183; E = Var = 4.
print(np.exp(-4.0))                       # 0.018315...
hours = rng.poisson(4, size=100_000)
print(hours.mean(), hours.var(ddof=1))    # near 4.0 and near 4.0

# --- The whiteboard posterior, two ways ------------------------
# Exact, in probabilities (the board's formula route):
prev, sens, fpr = 0.005, 0.98, 0.04
posterior = prev * sens / (prev * sens + (1 - prev) * fpr)
print(posterior)                          # 0.10961... = 49 / 447

# By simulation: 200,000 people, the board's test applied.
n = 200_000
has = rng.random(n) < prev
positive = np.where(has,
                    rng.random(n) < sens,
                    rng.random(n) < fpr)
print(has[positive].mean())               # near 0.11, not exact:
                                          # sampling noise is real

# --- The courier: expectation and variance, checked ------------
times = np.array([10.0, 20.0, 30.0])
probs = np.array([0.5, 0.3, 0.2])
mean = (times * probs).sum()              # 17.0
var = (times ** 2 * probs).sum() - mean ** 2
print(mean, var, np.sqrt(var))            # 17.0 61.0 7.8102...

draws = rng.choice(times, size=100_000, p=probs)
print(draws.mean(), draws.var(ddof=1))    # near 17.0 and near 61.0

# --- The normal, stated here and earned in MDS 3.02 ------------
# Fictional sensor: mean 70, standard deviation 5.
# About 95% of readings in (60, 80); about 2.3% above 80.
from math import erf, sqrt
phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
print(phi(2) - phi(-2), 1 - phi(2))       # 0.95449... 0.02275...

# =====================================================================
# Part 2 — the tutorial problems
# =====================================================================


def bayes_posterior(prevalence, sensitivity, false_positive_rate):
    joint = prevalence * sensitivity
    return joint / (joint + (1 - prevalence) * false_positive_rate)


# Problem 1 — the fraud detector.
# Per 100,000: 200 fraud, 198 caught; 99,800 honest, 998 flagged.
p1 = bayes_posterior(0.002, 0.99, 0.01)
print("Problem 1:", p1, "= 198 / 1196")    # about 0.1656

# Problem 2 — the sequential update.
# After the positive: 0.16 / 0.24 = 2/3. After the independent
# negative (a negative has probability 0.20 from a true case and
# 0.90 from a non-case, so sensitivity 0.20, false-positive
# rate 0.90 against the new prior): 4/13.
after_positive = bayes_posterior(0.20, 0.80, 0.10)
after_negative = bayes_posterior(after_positive, 0.20, 0.90)
print("Problem 2:", after_positive, after_negative)  # 2/3, 4/13

# Problem 3 — the trap.
# Per 100,000: 100 have it, 99 caught; 99,900 do not, 999 flagged.
p3 = bayes_posterior(0.001, 0.99, 0.01)
print("Problem 3:", p3, "= 99 / 1098")     # about 0.0902

# Extension — the false-positive rate at which a Problem 1 flag
# would mean fraud with probability exactly one half: the false
# positives must equal the 198 true positives, so the rate is
# 198 / 99,800, about 0.198 percent.
print("Extension fpr:", 198 / 99_800)      # about 0.001984
