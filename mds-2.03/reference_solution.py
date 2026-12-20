"""MDS 2.03 — reference solution.

Every number printed here was first computed by hand in the
lessons; this file is the second computation, checking the first.
Run it and compare line by line with Parts 2 and 3 and with the
Tutorial answers in exercise.md.
"""

import numpy as np


def hessian_fd(f, p, s=1e-3):
    p = np.asarray(p, dtype=float)
    n = len(p)
    H = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            ei = np.zeros(n); ei[i] = s
            ej = np.zeros(n); ej[j] = s
            H[i, j] = (f(p + ei + ej) - f(p + ei - ej)
                       - f(p - ei + ej) + f(p - ei - ej)) / (4 * s * s)
    return H


def gradient_descent(grad, value, p0, step, steps):
    p = np.array(p0, dtype=float)
    print(p, value(p))
    for _ in range(steps):
        p = p - step * grad(p)
        print(p, value(p))
    return p


# --- Part 2: the whiteboard function f(t) = t^3 + t at t = 1 -------
# Value 2, first derivative 4, second derivative 6.
# Quadratic map: 2 + 4d + 3d^2. Linear map: 2 + 4d.
f = lambda t: t ** 3 + t
for t in (1.1, 1.5, 2.0):
    d = t - 1.0
    quad = 2 + 4 * d + 3 * d ** 2
    lin = 2 + 4 * d
    print(t, f(t), quad, f(t) - quad, lin, f(t) - lin)
# 1.1 2.431 2.43 0.001 2.4 0.031 — quadratic error is 0.1 cubed
# 1.5 4.875 4.75 0.125 4.0 0.875 — quadratic error is 0.5 cubed
# 2.0 10.0 9.0 1.0 6.0 4.0       — quadratic error is 1 cubed

# --- Part 3: the MDS 2.01 surface, constant curvature --------------
h = lambda p: p[0] ** 2 + 2 * p[1] ** 2 + p[0]
print(hessian_fd(h, [1.0, 1.0]))
# [[2. 0.]
#  [0. 4.]]
print(np.linalg.eigvalsh(np.array([[2.0, 0.0], [0.0, 4.0]])))
# [2. 4.]

# --- Part 3: the moving surface r(x, y) = x^2 y + y^3 at (1, 2) -----
r = lambda p: p[0] ** 2 * p[1] + p[1] ** 3
print(r(np.array([1.0, 2.0])))          # 10.0
print(hessian_fd(r, [1.0, 2.0]))
# [[ 4.  2.]
#  [ 2. 12.]]
print(np.linalg.eigvalsh(np.array([[4.0, 2.0], [2.0, 12.0]])))
# [ 3.52786405 12.47213595]

# --- Part 3: the tilted bowl q(x, y) = 2x^2 + 2xy + 3y^2 -----------
Hq = np.array([[4.0, 2.0], [2.0, 6.0]])
eigs = np.linalg.eigvalsh(Hq)
print(eigs)                    # [2.76393202 7.23606798]
print(2.0 / eigs[-1])          # 0.2763932... the step-size cap

q = lambda p: 2 * p[0] ** 2 + 2 * p[0] * p[1] + 3 * p[1] ** 2
grad_q = lambda p: np.array([4 * p[0] + 2 * p[1], 2 * p[0] + 6 * p[1]])

p = np.array([1.0, 1.0])
print(q(p), grad_q(p))                       # 7.0 [6. 8.]
print(p - np.linalg.solve(Hq, grad_q(p)))    # [0. 0.] one Newton step

p = np.array([1.0, 1.0])
for _ in range(3):
    p = p - 0.1 * grad_q(p)
    print(p, q(p))
# [0.4 0.2] 0.6  ->  [0.2 0.] 0.08  ->  [0.12 -0.04] 0.024

# --- Tutorial Surface 1: x^2 + 9y^2, start (9, 1), step 0.05 -------
# Hessian diag(2, 18); eigenvalues 2 and 18; cap 2/18 = 0.111...
print(np.linalg.eigvalsh(np.array([[2.0, 0.0], [0.0, 18.0]])))
s1 = lambda p: p[0] ** 2 + 9 * p[1] ** 2
g1 = lambda p: np.array([2 * p[0], 18 * p[1]])
gradient_descent(g1, s1, [9.0, 1.0], 0.05, 5)
# values 90.0, 65.7, 53.145, ... final point about (5.31441, 0.00001),
# final value about 28.2430 — nearly all of it x's slow coordinate.

# Planted variant: step 0.12 is above the cap; y flips and grows.
p = np.array([9.0, 1.0])
for _ in range(2):
    p = p - 0.12 * g1(p)
    print(p)
# y runs 1 -> -1.16 -> 1.3456 (factor -1.16 each step): divergence
# in one coordinate only, while x still shrinks.

# --- Tutorial Surface 2: x^2 - 4y^2, start (1, 0.1), step 0.1 ------
print(np.linalg.eigvalsh(np.array([[2.0, 0.0], [0.0, -8.0]])))
s2 = lambda p: p[0] ** 2 - 4 * p[1] ** 2
g2 = lambda p: np.array([2 * p[0], -8 * p[1]])
gradient_descent(g2, s2, [1.0, 0.1], 0.1, 5)
# values 0.96, 0.5104, -0.010304 (crossing at step 2), -1.09834496,
# -4.2402120704 — x shrinks by 0.8, y grows by 1.8, each step.

# --- Tutorial Surface 3: x^2 + 0.01y^2, start (1, 10), step 0.5 ---
print(np.linalg.eigvalsh(np.array([[2.0, 0.0], [0.0, 0.02]])))
s3 = lambda p: p[0] ** 2 + 0.01 * p[1] ** 2
g3 = lambda p: np.array([2 * p[0], 0.02 * p[1]])
gradient_descent(g3, s3, [1.0, 10.0], 0.5, 5)
# x reaches zero in one step; y is multiplied by 0.99 each step.

p = np.array([1.0, 10.0])
for _ in range(50):
    p = p - 0.5 * g3(p)
print(p, s3(p))
# y about 6.05006067 after 50 steps, value about 0.36603234 — the
# time constant (about 100 steps per factor of e) is set by the
# small eigenvalue, 0.02.
