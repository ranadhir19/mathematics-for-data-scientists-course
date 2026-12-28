# MDS 4.01 reference solution — Convexity and Gradient Methods.
#
# Reproduces the Part 3 coding session verbatim, plus the computed
# proofs, priced remedies, and optional rescaled Trace B extension
# for the Part 4 tutorial exercise.

import math
import numpy as np


# --- The whiteboard bowl, rebuilt -------------------------------
def bowl(p):
    x, y = p
    return float(x * x + 4 * y * y)


def bowl_grad(p):
    x, y = p
    return np.array([2 * x, 8 * y])


# --- The ill-conditioned bowl: three methods, one start ---------
def ill(p):
    x, y = p
    return float(x * x + 25 * y * y)


def ill_grad(p):
    x, y = p
    return np.array([2 * x, 50 * y])


START = np.array([3.0, 3.0])  # loss 234.0


def run_gd(steps=50, lr=0.03):
    p = START.copy()
    losses = [ill(p)]
    for _ in range(steps):
        p = p - lr * ill_grad(p)
        losses.append(ill(p))
    return losses


def run_momentum(steps=50, lr=0.02, beta=0.8):
    p = START.copy()
    v = np.zeros(2)
    losses = [ill(p)]
    for _ in range(steps):
        v = beta * v - lr * ill_grad(p)
        p = p + v
        losses.append(ill(p))
    return losses


def run_adam(steps=50, lr=0.3, b1=0.9, b2=0.999, eps=1e-8):
    p = START.copy()
    m = np.zeros(2)
    v = np.zeros(2)
    losses = [ill(p)]
    for t in range(1, steps + 1):
        g = ill_grad(p)
        m = b1 * m + (1 - b1) * g
        v = b2 * v + (1 - b2) * g * g
        m_hat = m / (1 - b1 ** t)
        v_hat = v / (1 - b2 ** t)
        p = p - lr * m_hat / (np.sqrt(v_hat) + eps)
        losses.append(ill(p))
    return losses


# --- Tutorial: computed trace proofs & priced remedies ----------
def diagnose_trace_a():
    lr = 1.2
    factor = 1.0 - 2.0 * lr  # -1.4
    x = 3.0
    points, losses = [], []
    for _ in range(4):
        points.append(x)
        losses.append(x * x)
        x = x - lr * (2.0 * x)
    # Remedy: lr = 0.4 (< cap 0.5) -> factor 0.2
    xr, steps_to_1e3 = 3.0, 0
    while xr * xr >= 0.001:
        xr = xr - 0.4 * (2.0 * xr)
        steps_to_1e3 += 1
    return factor, points, losses, steps_to_1e3


def diagnose_trace_b():
    curv_x, curv_y = 2.0, 200.0
    ratio = curv_y / curv_x  # 100.0
    lr = 0.004
    steep_factor = 1.0 - curv_y * lr    # 0.2
    shallow_factor = 1.0 - curv_x * lr  # 0.992
    p = np.array([5.0, 1.0])
    checkpoints = {}
    for step in range(101):
        if step in (0, 10, 50, 100):
            checkpoints[step] = (float(p[0]), float(p[1]),
                                 float(p[0] ** 2 + 100.0 * p[1] ** 2))
        p = p - lr * np.array([2.0 * p[0], 200.0 * p[1]])
    return ratio, steep_factor, shallow_factor, checkpoints


def diagnose_trace_c():
    lr = 0.01
    factor = 1.0 - 2.0 * lr  # 0.98
    x = 0.0
    for _ in range(20):
        x = x - lr * 2.0 * (x - 4.0)
    loss_20 = (x - 4.0) ** 2
    steps_99_slow = math.ceil(math.log(0.01) / math.log(factor))
    steps_99_fast = math.ceil(math.log(0.01) / math.log(1.0 - 2.0 * 0.1))
    return factor, x, loss_20, steps_99_slow, steps_99_fast


def extension_rescaled_trace_b(lr_unscaled=0.004, lr_rescaled=0.1, tol=0.01):
    # Unscaled: f(x, y) = x^2 + 100 y^2, start (5, 1)
    p = np.array([5.0, 1.0])
    s_unscaled = 0
    while p[0] ** 2 + 100.0 * p[1] ** 2 >= tol:
        p = p - lr_unscaled * np.array([2.0 * p[0], 200.0 * p[1]])
        s_unscaled += 1
    # Rescaled: u = 10 y => f(x, u) = x^2 + u^2, start (5, 10)
    q = np.array([5.0, 10.0])
    s_same_lr = 0
    while q[0] ** 2 + q[1] ** 2 >= tol:
        q = q - lr_unscaled * np.array([2.0 * q[0], 2.0 * q[1]])
        s_same_lr += 1
    q2 = np.array([5.0, 10.0])
    s_fast_lr = 0
    while q2[0] ** 2 + q2[1] ** 2 >= tol:
        q2 = q2 - lr_rescaled * np.array([2.0 * q2[0], 2.0 * q2[1]])
        s_fast_lr += 1
    return s_unscaled, s_same_lr, s_fast_lr


def main():
    p = np.array([2.0, 1.0])
    for step in range(3):
        print("bowl", step, np.round(p, 4).tolist(), round(bowl(p), 4))
        p = p - 0.1 * bowl_grad(p)

    p = np.array([2.0, 1.0])
    for step in range(3):
        print("greedy", step, round(bowl(p), 4))
        p = p - 0.3 * bowl_grad(p)

    for name, losses in [("gd", run_gd()), ("momentum", run_momentum()),
                         ("adam", run_adam())]:
        print(name, round(losses[10], 4), round(losses[50], 6))

    fa, pts_a, los_a, s_rem_a = diagnose_trace_a()
    print("trace_a factor", round(fa, 4),
          "points", [round(v, 4) for v in pts_a],
          "losses", [round(v, 4) for v in los_a],
          "remedy_lr0.4_steps", s_rem_a)

    ratio, sf, shf, ck = diagnose_trace_b()
    print("trace_b ratio", round(ratio, 1),
          "steep_factor", round(sf, 4), "shallow_factor", round(shf, 4))
    for st in (0, 10, 50, 100):
        x, y, los = ck[st]
        print(f"trace_b step {st} x {x:.4f} y {y:.4f} loss {los:.4f}")

    fc, x20, l20, s99_slow, s99_fast = diagnose_trace_c()
    print(f"trace_c factor {fc:.4f} step20 x {x20:.4f} loss {l20:.4f} "
          f"steps99_lr0.01 {s99_slow} steps99_lr0.1 {s99_fast}")

    su, ss, sfast = extension_rescaled_trace_b()
    print(f"extension_trace_b unscaled_lr0.004 {su} "
          f"rescaled_lr0.004 {ss} rescaled_lr0.1 {sfast}")


if __name__ == "__main__":
    main()
