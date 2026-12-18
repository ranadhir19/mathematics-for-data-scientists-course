import numpy as np

# ---------- Dataset A: fictional bakery pop-up, six days ----------
# columns: extra staff, rainy periods; target: trays sold
staff = np.array([0., 1., 2., 3., 4., 5.])
rain  = np.array([1., 0., 2., 1., 0., 2.])
trays = np.array([1., 7., 10., 14., 16., 15.])
A = np.column_stack([np.ones(6), staff, rain])

# Route 1: the normal equations (from scratch)
beta_ne = np.linalg.solve(A.T @ A, A.T @ trays)
print(beta_ne)                    # [ 4.  3. -1.]

# Route 2: QR factorisation of the design itself (from scratch)
Q, R = np.linalg.qr(A)
beta_qr = np.linalg.solve(R, Q.T @ trays)
print(beta_qr)                    # [ 4.  3. -1.]

# The referee: the library solver, used only to check
print(np.linalg.lstsq(A, trays, rcond=None)[0])   # [ 4.  3. -1.]

# The module's check: residuals perpendicular to the design
resid = trays - A @ beta_ne
print(resid)                      # [-2.  0.  2.  2.  0. -2.]
print(A.T @ resid)                # [0. 0. 0.] — perpendicular
print((resid ** 2).sum())         # 16.0
print(((trays - trays.mean()) ** 2).sum())   # 165.5
# share accounted for: 1 - 16 / 165.5, about 0.9033

# The honesty numbers: forming the Gram matrix squares the
# condition number — about 6.99 becomes about 48.85
print(np.linalg.cond(A))          # about 6.9895
print(np.linalg.cond(A.T @ A))    # about 48.8535

# ---------- Dataset B: fictional courier shifts, three scores ----
B = np.array([[7., 5., 3.],
              [4., 5., 1.],
              [5., 3., 2.],
              [3., 2., 2.],
              [7., 6., 3.],
              [4., 3., 1.]])
mean = B.mean(axis=0)
print(mean)                       # [5. 4. 2.]
Bc = B - mean                     # centre first — the starter
                                  # helper's defect was skipping
                                  # exactly this line
U, s, Vt = np.linalg.svd(Bc, full_matrices=False)
var = s ** 2 / (len(B) - 1)
print(var)                        # about [5.0095 0.8517 0.1387]
print(var / var.sum())            # about [0.8349 0.1420 0.0231]

# Cross-check by the covariance route (MDS 1.03)
print(np.linalg.eigvalsh(np.cov(Bc, rowvar=False))[::-1])
# about [5.0095 0.8517 0.1387] — the two routes agree

# The trap, exhibited: the SAME SVD on uncentred data reports a
# first share of about 0.9834 — distance from zero, not spread
s_bad = np.linalg.svd(B, compute_uv=False)
var_bad = s_bad ** 2 / (len(B) - 1)
print(var_bad / var_bad.sum())    # about [0.9834 0.0142 0.0023]

# Price the compression, counted a second way
for k in (1, 2):
    recon = (Bc @ Vt[:k].T) @ Vt[:k]
    print(k, ((Bc - recon) ** 2).sum())   # about 4.9524, then
                                          # about 0.6937, of 30.0
print((Bc ** 2).sum())            # 30.0 — total squared size
