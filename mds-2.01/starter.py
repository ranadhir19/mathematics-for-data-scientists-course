"""MDS 2.01 — starter code for the Coding Session and the Tutorial.

The functions from the lessons are built for you. The computations
are left blank: fill each one in, run the file, and check your
output against your hand computation before you look at
reference_solution.py.

A gradient is not finished when it is computed. It is finished when
it has been checked by a second route and read aloud as a sentence
about the model.
"""

import numpy as np

# The teaching surface from Parts 1-2 (invented for this topic)
def h(x, y):
    return x ** 2 + 2 * y ** 2 + x

# The cubic from Part 3
def p(t):
    return t ** 3 - 2 * t

# Part 3: write the analytic gradient of h here, then check it
# against forward and central finite differences at (1, 1) with
# steps 0.1 and 0.01. Hand figures from Part 2: the gradient at
# (1, 1) is (3, 4), length 5.
# def h_grad(x, y):
#     return np.array([...])   # your lines here

# Part 3: the Jacobian of u = x^2 + y, v = x*y at (2, 3).
# Hand figures from Part 3: rows (4, 1) and (3, 2), determinant 5.
# def jacobian(x, y):
#     return np.array([...])   # your lines here

# Tutorial Task 1: f(x, y) = x^2 * y + y^3 at (1, 2)
def f(x, y):
    return x ** 2 * y + y ** 3

# Task 1: compute f(1, 2) and its gradient by hand, then in code.

# Tutorial Task 2: u = x + 2y, v = x^2 - y at (2, 1)
# Task 2: write the Jacobian, evaluate it, compute its determinant,
# and state what the determinant's sign adds beyond its size.

# Tutorial Task 3: the one-parameter model loss
def loss(m):
    return (m - 1) ** 2 + (2 * m - 5) ** 2

# Task 3: at m = 2 compute the loss and its derivative by hand,
# take one descent step of size 0.1, compute the new loss, then
# solve for the slope where the derivative is zero.
