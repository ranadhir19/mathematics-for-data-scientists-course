"""MDS Capstone 1 — starter code.

Data loading and the validation harness are built for you. The PCA
helper below contains ONE deliberate defect, of a kind this course
has named before. Your cross-checks exist to catch it.

The library is allowed only as the referee that checks your work.
"""

import numpy as np

# ---------- Dataset A: fictional bakery pop-up, six days ----------
staff = np.array([0., 1., 2., 3., 4., 5.])
rain = np.array([1., 0., 2., 1., 0., 2.])
trays = np.array([1., 7., 10., 14., 16., 15.])
A = np.column_stack([np.ones(6), staff, rain])

# ---------- Dataset B: fictional courier shifts, three scores ----
B = np.array([[7., 5., 3.],
              [4., 5., 1.],
              [5., 3., 2.],
              [3., 2., 2.],
              [7., 6., 3.],
              [4., 3., 1.]])


def pca_helper(data):
    """PCA variance shares via SVD. WARNING: contains the planted defect."""
    s = np.linalg.svd(data, compute_uv=False)
    var = s ** 2 / (len(data) - 1)
    return var, var / var.sum()


def validation_harness():
    """Print the library referee results beside your own."""
    print("Referee least squares:", np.linalg.lstsq(A, trays, rcond=None)[0])
    print("Referee PCA variances (centred):",
          np.linalg.eigvalsh(np.cov(B - B.mean(axis=0), rowvar=False))[::-1])


if __name__ == "__main__":
    validation_harness()
    var, shares = pca_helper(B)
    print("Starter PCA variances:", var)
    print("Starter PCA shares:", shares)
    # TODO: implement least squares by the normal equations and by
    # a QR or SVD route; cross-check PCA against the covariance route.
