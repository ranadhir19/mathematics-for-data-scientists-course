# MDS 4.02 starter code — Constraints and Regularisation.
#
# Convention: ridge and lasso weights in this topic are defined
# against the residual sum of squares (RSS) with no averaging
# factor (ridge divides by 1 + lam; lasso soft-thresholds at
# lam / 2 on an orthonormal design).

import numpy as np

# --- Part 3: Two orthonormal features, four fictional rows ------
u = np.array([1.0, 1.0, -1.0, -1.0]) / 2
v = np.array([1.0, -1.0, 1.0, -1.0]) / 2
w = np.array([1.0, -1.0, -1.0, 1.0]) / 2  # perpendicular to both
X = np.column_stack([u, v])
y = 3 * u + 0.8 * v + 0.6 * w  # [2.2, 0.8, -1.4, -1.6]
ols = X.T @ y  # orthonormal: X^T X = I -> [3.0, 0.8]


def rss(b):
    r = y - X @ b
    return float(r @ r)


def ridge_orthonormal(ols_coef, lam):
    """Minimise RSS + lam * (b1^2 + b2^2) on an orthonormal design."""
    return ols_coef / (1 + lam)


def lasso_orthonormal(ols_coef, lam):
    """Minimise RSS + lam * (|b1| + |b2|) on an orthonormal design."""
    return np.sign(ols_coef) * np.maximum(np.abs(ols_coef) - lam / 2, 0)


# --- Tutorial: translation functions (TODO) ---------------------
def implied_l2_budget(coef):
    """Return sum(b_j^2) for a recorded ridge solution."""
    raise NotImplementedError("Compute the implied L2 squared-size budget")


def implied_l1_budget(coef):
    """Return sum(|b_j|) for a recorded lasso solution."""
    raise NotImplementedError("Compute the implied L1 absolute-size budget")


def first_order_rss_change(multiplier, delta_budget):
    """First-order local estimate of change in achievable RSS:
    -multiplier * delta_budget (tightening has delta_budget < 0)."""
    raise NotImplementedError("Compute the local first-order RSS change")


# --- Translation template (complete all three lines per problem) -
TRANSLATION_TEMPLATE = {
    "Problem 1 (ridge)": {
        "constraint_twin": "",
        "computed_budget": "",
        "multiplier_meaning_with_direction": "",
    },
    "Problem 2 (lasso)": {
        "constraint_twin": "",
        "computed_budget": "",
        "multiplier_meaning_with_direction": "",
    },
    "Problem 3 (spend cap)": {
        "penalty_twin": "",
        "computed_budget": "",
        "multiplier_meaning_with_direction": "",
    },
}


if __name__ == "__main__":
    print("ols", ols.tolist(), "rss at ols", round(rss(ols), 4))
    for lam in (1, 3, 9):
        b = ridge_orthonormal(ols, lam)
        print("ridge", lam, b.tolist(), round(rss(b), 4))
    for lam in (1, 2, 4):
        b = lasso_orthonormal(ols, lam)
        print("lasso", lam, b.tolist(), round(rss(b), 4))
    print("Complete implied_l2_budget, implied_l1_budget, "
          "first_order_rss_change, and TRANSLATION_TEMPLATE.")
