"""MDS 2.03 — starter code for the Coding Session and the Tutorial.

The finite-difference Hessian from Part 3 and a plain
gradient-descent loop are built for you. The prediction sheet is
left blank: for each Tutorial surface, write the prediction from
the Hessian alone BEFORE you run the descent.

Never ask an optimiser to walk terrain you have not read.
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


def gradient_descent(grad, p0, step, steps):
    p = np.array(p0, dtype=float)
    trace = [p.copy()]
    for _ in range(steps):
        p = p - step * grad(p)
        trace.append(p.copy())
    return trace


# PREDICTION SHEET — fill this in, in writing, before any run.
# Surface 1 (x^2 + 9y^2, start (9, 1), step 0.05):
#   Hessian: ______  Eigenvalues: ______  Terrain: ______
#   Step cap: ______  Prediction: ________________________
# Surface 2 (x^2 - 4y^2, start (1, 0.1), step 0.1):
#   Hessian: ______  Eigenvalues: ______  Terrain: ______
#   Step cap: ______  Prediction: ________________________
# Surface 3 (x^2 + 0.01y^2, start (1, 10), step 0.5):
#   Hessian: ______  Eigenvalues: ______  Terrain: ______
#   Step cap: ______  Prediction: ________________________


if __name__ == "__main__":
    # The tilted bowl from Part 3: q(x, y) = 2x^2 + 2xy + 3y^2.
    q = lambda p: 2 * p[0] ** 2 + 2 * p[0] * p[1] + 3 * p[1] ** 2
    print(hessian_fd(q, [1.0, 1.0]))
    # expect [[4. 2.]
    #         [2. 6.]]  <- constant: a quadratic's map is exact
    print(np.linalg.eigvalsh(np.array([[4.0, 2.0], [2.0, 6.0]])))
    # expect [2.76393202 7.23606798]
