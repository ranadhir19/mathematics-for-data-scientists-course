"""MDS 1.03 starter code — PCA from SVD, and the tutorial variance account.

Fill in the blanks marked TODO. The reference solution is in
reference_solution.py — work first, compare after.
"""
import numpy as np

# The fictional workstation data from Part 1:
# temperature deviation, pressure deviation (invented units)
X = np.array([[5., 5.],
              [3., 4.],
              [4., 3.],
              [2., 2.],
              [6., 6.]])

# TODO: compute the column means and centre the data.
mean = None
Xc = None

# TODO: run the SVD on the centred data and print the singular values.
# U, s, Vt = np.linalg.svd(Xc, full_matrices=False)

# TODO: turn the singular values into component variances
# (square them and divide by the number of rows minus one)
# and print each component's share of the total variance.

# TODO: cross-check with the covariance route:
# form the covariance matrix of the centred data and print its
# eigenvalues — they should match the component variances.

# Tutorial (Part 4): the four component variances of the provided
# fictional dataset. Compute the shares and running totals, then
# apply the ninety-percent rule stated in advance.
variances = np.array([9., 4., 1., 0.25])
# TODO: shares = variances / variances.sum()
# TODO: running = np.cumsum(shares)
# TODO: print the shares, the running totals, and the first count
# whose running total reaches ninety percent.
