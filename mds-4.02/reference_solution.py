# MDS 4.02 reference solution — Constraints and Regularisation.
#
# Convention: ridge and lasso weights in this topic are defined
# against the residual sum of squares (RSS) with no averaging
# factor (ridge divides by 1 + lam; lasso soft-thresholds at
# lam / 2 on an orthonormal design).

import numpy as np

# --- The design: two orthonormal features, four fictional rows --
u = np.array([1.0, 1.0, -1.0, -1.0]) / 2
v = np.array([1.0, -1.0, 1.0, -1.0]) / 2
w = np.array([1.0, -1.0, -1.0, 1.0]) / 2  # perpendicular to both
X = np.column_stack([u, v])
y = 3 * u + 0.8 * v + 0.6 * w  # [2.2, 0.8, -1.4, -1.6]


def rss(b):
    r = y - X @ b
    return float(r @ r)


def implied_l2_budget(coef):
    c = np.asarray(coef, dtype=float)
    return float(np.sum(c * c))


def implied_l1_budget(coef):
    c = np.asarray(coef, dtype=float)
    return float(np.sum(np.abs(c)))


def first_order_rss_change(multiplier, delta_budget):
    return float(-multiplier * delta_budget)


def main():
    # Whiteboard equality problem: min x^2 + 2 y^2 s.t. x + y = b
    # Optimum: x = 2b/3, y = b/3, cost(b) = 2 b^2 / 3, price = 4b/3.
    cost = lambda b: 2.0 * b * b / 3.0
    print("whiteboard cost(3)", round(cost(3.0), 4),
          "cost(3.01)", round(cost(3.01), 4),
          "finite_rise", round(cost(3.01) - cost(3.0), 4),
          "price_pred", round(4.0 * 0.01, 4))

    # Part 3 orthonormal design & OLS
    print("orthonormal", float(u @ u), float(v @ v), float(u @ v),
          float(u @ w), float(v @ w))
    ols = X.T @ y  # orthonormal: X^T X = I
    print("ols", [round(float(v_), 4) for v_ in ols],
          "rss at ols", round(rss(ols), 4))

    # --- Ridge: minimise RSS + lam * (b1^2 + b2^2) --------------
    # Orthonormal design: the solution is ols / (1 + lam).
    for lam in (1, 3, 9):
        b = ols / (1 + lam)
        print("ridge", lam, [round(float(v_), 4) for v_ in b],
              "rss", round(rss(b), 4),
              "l2_budget", round(implied_l2_budget(b), 4))

    # --- Lasso: minimise RSS + lam * (|b1| + |b2|) --------------
    # Orthonormal design: soft threshold at lam / 2.
    for lam in (1, 2, 4, 6):
        b = np.sign(ols) * np.maximum(np.abs(ols) - lam / 2, 0)
        print("lasso", lam, [round(float(v_), 4) for v_ in b],
              "rss", round(rss(b), 4),
              "l1_budget", round(implied_l1_budget(b), 4))

    # --- The geometry at L1 budget t = 2 ------------------------
    corner = np.array([2.0, 0.0])
    print("corner L1 size", round(implied_l1_budget(corner), 4),
          "corner squared distance to ols",
          round(float(((corner - ols) ** 2).sum()), 4))

    # --- Tutorial Problems 1-3 & Extension ----------------------
    b1 = [0.5, 1.0]
    b2 = [0.0, -1.5, 0.5]
    t1 = implied_l2_budget(b1)
    t2 = implied_l1_budget(b2)
    ext_rise = first_order_rss_change(multiplier=4.0, delta_budget=-0.10)
    print("tutorial p1_l2_budget", round(t1, 4), "multiplier 4")
    print("tutorial p2_l1_budget", round(t2, 4), "multiplier 2")
    print("tutorial p3_cap 10 multiplier 3 dropped_constant -30")
    print("extension p1_tighten_to_1.15 first_order_rss_rise",
          round(ext_rise, 4))


if __name__ == "__main__":
    main()
