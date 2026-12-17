"""MDS 1.03 reference solution.

Part 2: eigenvalues of ((3, 2), (2, 3)) by the hand route, verified in code.
Part 3: PCA from SVD on the fictional workstation data, cross-checked
against the covariance eigendecomposition, with priced compression.
Part 4: the tutorial answers — shares, running totals, and the component
count defended two independent ways.
"""
import numpy as np

# --- Part 2: eigenvalues by hand, verified ---------------------------------
A = np.array([[3., 2.],
              [2., 3.]])
# Hand route: eigenvalues 5 and 1; directions (1, 1) and (1, -1).
print("A @ (1, 1)  =", A @ np.array([1., 1.]))    # [5. 5.] = 5 * (1, 1)
print("A @ (1, -1) =", A @ np.array([1., -1.]))   # [1. -1.] = 1 * (1, -1)
print("eigenvalues:", np.linalg.eigvalsh(A))       # [1. 5.]
print("singular values:", np.linalg.svd(A)[1])     # [5. 1.]

# --- Part 3: PCA from SVD, checked two ways -------------------------------
# The fictional workstation data from Part 1:
# temperature deviation, pressure deviation (invented units)
X = np.array([[5., 5.],
              [3., 4.],
              [4., 3.],
              [2., 2.],
              [6., 6.]])
mean = X.mean(axis=0)
print(mean)                 # [4. 4.]
Xc = X - mean               # centre first — never skip this
print(Xc)
# [[ 1.  1.] [-1.  0.] [ 0. -1.] [-2. -2.] [ 2.  2.]]

# PCA route one: SVD of the centred data
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
print(s)                    # [4.35889894 1.] (signs in Vt may vary)
var = s ** 2 / (len(X) - 1)
print(var)                  # [4.75 0.25]
print(var / var.sum())      # [0.95 0.05] — 95 percent, 5 percent
print(Vt)                   # rows are the component directions,
                            # up to sign: diagonal, then anti-diagonal

# PCA route two: eigendecomposition of the covariance matrix
cov = np.cov(Xc, rowvar=False)
print(cov)                  # [[2.5  2.25] [2.25 2.5 ]]
print(np.linalg.eigvalsh(cov))   # [0.25 4.75] — the same variances

# Scores on the first component, with the direction fixed
# in the positive diagonal orientation (sign is a convention)
pc1 = np.array([1., 1.]) / np.sqrt(2.)
scores = Xc @ pc1
print(scores)   # [ 1.41421356 -0.70710678 -0.70710678
                #  -2.82842712  2.82842712]

# Price the compression: rebuild from component one alone
recon = np.outer(scores, pc1)
print(((Xc - recon) ** 2).sum())   # 1.0 — squared error kept out
print((Xc ** 2).sum())             # 20.0 — total squared size
# 1 of 20 is 5 percent lost, matching the variance account.

# --- Part 4: tutorial answers ---------------------------------------------
variances = np.array([9., 4., 1., 0.25])
shares = variances / variances.sum()
running = np.cumsum(shares)
print("shares (percent):", np.round(shares * 100, 2))
# [63.16 28.07  7.02  1.75]
print("running totals (percent):", np.round(running * 100, 2))
# [ 63.16  91.23  98.25 100.  ]
# The ninety-percent rule, stated in advance, first holds at two
# components. The marginal gains collapse after the second component
# (7.02 and 1.75 percent against 28.07), so the structural defence
# agrees: keep two, drop two, priced loss about 8.77 percent.
print("priced loss at two components (percent):",
      round((1 - running[1]) * 100, 2))   # 8.77
