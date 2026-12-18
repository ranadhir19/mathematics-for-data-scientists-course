"""MDS 2.01 — reference solution.

Every number printed here was first computed by hand in the lessons;
this file is the second computation, checking the first. Run it and
compare line by line with Parts 2 and 3 and with the Tutorial answers
in exercise.md.
"""

import numpy as np

# The teaching surface from Parts 1-2 (invented for this topic)
def h(x, y):
    return x ** 2 + 2 * y ** 2 + x

def h_grad(x, y):
    return np.array([2 * x + 1, 4 * y])   # analytic gradient

print(h(1., 1.))            # 4.0
print(h_grad(1., 1.))       # [3. 4.] — length 5, the 3-4-5 triangle
print(np.linalg.norm(h_grad(1., 1.)))   # 5.0

# The walked descent step from Part 2, checked in code
step = 0.5 * h_grad(1., 1.) / 5.0       # 0.5 along the unit gradient
new = np.array([1., 1.]) - step
print(new)                  # [0.7 0.6]
print(h(*new))              # 1.91 — down from 4.0, as advertised

# Finite differences on the quadratic: forward vs central
for s in (0.1, 0.01):
    fx_fwd = (h(1 + s, 1.) - h(1., 1.)) / s
    fx_ctr = (h(1 + s, 1.) - h(1 - s, 1.)) / (2 * s)
    fy_fwd = (h(1., 1 + s) - h(1., 1.)) / s
    fy_ctr = (h(1., 1 + s) - h(1., 1 - s)) / (2 * s)
    print(s, fx_fwd, fx_ctr, fy_fwd, fy_ctr)
# 0.1  -> 3.1, 3.0, 4.2, 4.0 (central exact: third derivative is 0)
# 0.01 -> 3.01, 3.0, 4.02, 4.0

# The cubic: central is much better, not exact
def p(t):
    return t ** 3 - 2 * t

print(p(2.), 3 * 2. ** 2 - 2)   # 4.0, true derivative 10.0
for s in (0.1, 0.01):
    fwd = (p(2 + s) - p(2.)) / s
    ctr = (p(2 + s) - p(2 - s)) / (2 * s)
    print(s, fwd, ctr, fwd - 10, ctr - 10)
# 0.1  -> 10.61, 10.01: errors 0.61 and 0.01
# 0.01 -> 10.0601, 10.0001: errors about 0.0601 and 0.0001
# Forward error shrinks like the step; central like its square.

# The Jacobian of u = x^2 + y, v = x*y at (2, 3)
def jacobian(x, y):
    return np.array([[2 * x, 1.],    # u's partial rates
                     [y, x]])        # v's partial rates

J = jacobian(2., 3.)
print(J)                    # [[4. 1.] [3. 2.]]
print(round(float(np.linalg.det(J)), 10))     # 5.0 — local area scaling about 5

# Tutorial Task 1: f(x, y) = x^2 * y + y^3 at (1, 2)
def f(x, y):
    return x ** 2 * y + y ** 3

print(f(1., 2.))            # 10.0
print(np.array([2 * 1. * 2., 1. ** 2 + 3 * 2. ** 2]))   # [ 4. 13.]

# Tutorial Task 2: u = x + 2y, v = x^2 - y at (2, 1)
print(2. + 2 * 1., 2. ** 2 - 1.)   # 4.0 3.0 — the outputs
J2 = np.array([[1., 2.], [2 * 2., -1.]])
print(J2)                   # [[ 1.  2.] [ 4. -1.]]
print(round(float(np.linalg.det(J2)), 10))    # -9.0 — signed: orientation flips

# Tutorial Task 3: the one-parameter model loss
def loss(m):
    return (m - 1) ** 2 + (2 * m - 5) ** 2

def loss_grad(m):
    return 2 * (m - 1) + 4 * (2 * m - 5)

print(loss(2.))             # 2.0
print(loss_grad(2.))        # -2.0
m_new = 2. - 0.1 * loss_grad(2.)
print(m_new)                # 2.2 — one step of 0.1
print(loss(m_new))          # 1.8 — down, as the sign promised
# Optimum: 10m - 22 = 0, so m = 2.2 — the step landed exactly on
# it. Explained arithmetic, not a general skill (see exercise.md).
print(22. / 10.)            # 2.2
