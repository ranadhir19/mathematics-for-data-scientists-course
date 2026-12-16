"""MDS 1.02 — starter code for the Coding Session and the Tutorial.

The arrays from the lessons are built for you. The operations are
left blank: fill each one in, run the file, and check your output
against your hand computation before you look at
reference_solution.py.

Two computations, checking each other — that is the whole course.
"""

import numpy as np

# The fictional bench data from Part 1: input setting, response
x = np.array([0., 1., 2.])
y = np.array([3., 2., 7.])

# Part 3, beat 1: build the design matrix — a ones column, then the
# input column — and print the two normal-equation products. Hand
# figures from Part 2: transpose-times-itself is ((3, 3), (3, 5));
# transpose-times-response is (12, 16).
# X = np.column_stack([np.ones_like(x), x])
# print(X.T @ X)   # your lines here
# print(X.T @ y)

# Part 3, beat 2: the library fit. The board's line is intercept 2,
# slope 2; predictions 2, 4, 6; residuals 1, -2, 1; squared sum 6.
# sol, ss, rank, sv = np.linalg.lstsq(X, y, rcond=None)
# print(sol)       # your lines here

# Part 3, beat 3: the board's verification in code — dot the
# residuals with both design columns. Both must come to zero.
# print(resid @ X[:, 0])   # your lines here
# print(resid @ X[:, 1])

# The whiteboard projection from Part 2
v = np.array([4., 2.])
u = np.array([1., 1.])

# Part 3, beat 4: project v onto u. The board's answer is (3, 3),
# and the leftover dots with u to zero.
# proj = (v @ u) / (u @ u) * u   # your lines here
# print(proj)
# print((v - proj) @ u)

# Tutorial tasks (Part 4) — inputs zero to three for all three tasks
x4 = np.array([0., 1., 2., 3.])
X4 = np.column_stack([np.ones_like(x4), x4])
y1 = np.array([2., 2., 4., 8.])     # Task 1: fit it
y2 = np.array([1., 2., 5., 10.])    # Task 2: read the pattern
y3 = np.array([2., 4., 6., 20.])    # Task 3: test the suspect

# Task 1: fit y1 with the library solver; list the residuals and run
# both orthogonality checks against the columns of X4.
# Task 2: y2's fitted line is provided in exercise.md — reproduce
# its residuals in code, then check whether one plus the square of
# the input reproduces y2 exactly.
# Task 3: refit on the first three points of y3 only; use that line
# to predict at input three and price the disagreement with the
# recorded 20.

# Write your three computations below, one per task.
