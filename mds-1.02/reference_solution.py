"""MDS 1.02 — reference solution.

Every number printed here was first computed by hand in the lessons;
this file is the second computation, checking the first. Run it and
compare line by line with Parts 2 and 3 and with the Tutorial answers
in exercise.md.
"""

import numpy as np

# The fictional bench data from Part 1: input setting, response
x = np.array([0., 1., 2.])
y = np.array([3., 2., 7.])

# Design matrix: a ones column (intercept), then the input column
X = np.column_stack([np.ones_like(x), x])
print(X.T @ X)   # [[3. 3.] [3. 5.]] — the board's matrix
print(X.T @ y)   # [12. 16.] — the board's right-hand side

# The library route: factorises X itself, never forms X.T @ X
sol, ss, rank, sv = np.linalg.lstsq(X, y, rcond=None)
print(sol)       # [2. 2.] — intercept 2, slope 2, the board's line
pred = X @ sol
resid = y - pred
print(pred)      # [2. 4. 6.]
print(resid)     # [ 1. -2.  1.]
print(ss)        # [6.] — the sum of squared residuals

# The board's verification, in code: residuals vs both columns
# (rounded for display: the raw values are zero within floating-point dust)
print(round(float(resid @ X[:, 0]), 10))   # 0.0 — perpendicular to the ones column
print(round(float(resid @ X[:, 1]), 10))   # 0.0 — perpendicular to the input column

# The whiteboard projection, Part 2
v = np.array([4., 2.])
u = np.array([1., 1.])
proj = (v @ u) / (u @ u) * u
print(proj)              # [3. 3.]
print((v - proj) @ u)    # 0.0 — the leftover is perpendicular

# Tutorial Task 1: fit responses 2, 2, 4, 8 at inputs 0 to 3
x4 = np.array([0., 1., 2., 3.])
X4 = np.column_stack([np.ones_like(x4), x4])
y1 = np.array([2., 2., 4., 8.])
s1, _, _, _ = np.linalg.lstsq(X4, y1, rcond=None)
print(s1)                # [1. 2.] — intercept 1, slope 2
r1 = y1 - X4 @ s1
print(r1)                # [ 1. -1. -1.  1.]
print(round(float(r1 @ X4[:, 0]), 10))     # 0.0 — first orthogonality check
print(round(float(r1 @ X4[:, 1]), 10))     # 0.0 — second orthogonality check

# Tutorial Task 2: the provided fit of responses 1, 2, 5, 10
y2 = np.array([1., 2., 5., 10.])
s2, _, _, _ = np.linalg.lstsq(X4, y2, rcond=None)
print(np.round(s2, 10) + 0.0)  # [0. 3.] — intercept 0, slope 3
print(y2 - X4 @ s2)      # [ 1. -1. -1.  1.] — the bowed pattern
print(1 + x4 ** 2)       # [ 1.  2.  5. 10.] — a quadratic fits exactly

# Tutorial Task 3: refit without the suspect point
y3 = np.array([2., 4., 6.])
X3 = np.column_stack([np.ones(3), x4[:3]])
s3, _, _, _ = np.linalg.lstsq(X3, y3, rcond=None)
print(s3)                # [2. 2.] — the clean line, zero residuals
print(round(float(s3[0] + 3 * s3[1]), 10))  # 8.0 — its prediction at input three
print(round(float(20 - (s3[0] + 3 * s3[1])), 10))  # 12.0 — the priced disagreement

# Extension: the full four-point fit, bent by the bad point
y3f = np.array([2., 4., 6., 20.])
s3f, _, _, _ = np.linalg.lstsq(X4, y3f, rcond=None)
print(s3f)               # [-0.4  5.6] — slope dragged from 2 to 5.6
