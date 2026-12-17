"""Validate the MDS 1.03 reference solution's numbers. Exit 0 = green."""
import subprocess, sys
import numpy as np

ok = True

def check(name, cond):
    global ok
    print(("PASS" if cond else "FAIL"), name)
    if not cond:
        ok = False

A = np.array([[3., 2.], [2., 3.]])
check("eigen application (1,1)", np.allclose(A @ [1., 1.], [5., 5.]))
check("eigen application (1,-1)", np.allclose(A @ [1., -1.], [1., -1.]))
check("eigenvalues 5 and 1", np.allclose(sorted(np.linalg.eigvalsh(A)), [1., 5.]))
check("singular values 5 and 1", np.allclose(np.linalg.svd(A)[1], [5., 1.]))

X = np.array([[5., 5.], [3., 4.], [4., 3.], [2., 2.], [6., 6.]])
check("means (4, 4)", np.allclose(X.mean(axis=0), [4., 4.]))
Xc = X - X.mean(axis=0)
s = np.linalg.svd(Xc, full_matrices=False)[1]
check("centred singular values", np.allclose(s, [4.35889894, 1.], atol=1e-8))
var = s ** 2 / (len(X) - 1)
check("component variances 4.75 / 0.25", np.allclose(var, [4.75, 0.25]))
check("shares 0.95 / 0.05", np.allclose(var / var.sum(), [0.95, 0.05]))
cov = np.cov(Xc, rowvar=False)
check("covariance matrix", np.allclose(cov, [[2.5, 2.25], [2.25, 2.5]]))
check("covariance eigenvalues agree", np.allclose(np.linalg.eigvalsh(cov), [0.25, 4.75]))
pc1 = np.array([1., 1.]) / np.sqrt(2.)
scores = Xc @ pc1
check("scores", np.allclose(scores, [1.41421356, -0.70710678, -0.70710678, -2.82842712, 2.82842712], atol=1e-8))
recon = np.outer(scores, pc1)
check("reconstruction error 1 of 20", np.isclose(((Xc - recon) ** 2).sum(), 1.0) and np.isclose((Xc ** 2).sum(), 20.0))

v = np.array([9., 4., 1., 0.25])
shares = v / v.sum()
check("tutorial shares", np.allclose(shares * 100, [63.15789474, 28.07017544, 7.01754386, 1.75438596], atol=1e-6))
check("tutorial running totals", np.allclose(np.cumsum(shares) * 100, [63.15789474, 91.22807018, 98.24561404, 100.], atol=1e-6))
check("tutorial priced loss 8.77", np.isclose((1 - np.cumsum(shares)[1]) * 100, 8.77, atol=0.01))

r = subprocess.run([sys.executable, "reference_solution.py"], capture_output=True, text=True,
                   cwd=__file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
check("reference_solution.py runs clean", r.returncode == 0)
if r.returncode != 0:
    print(r.stderr[-2000:])

print("ALL PASS" if ok else "FAILURES PRESENT")
sys.exit(0 if ok else 1)
