# MDS 4.01 starter code — Convexity and Gradient Methods.
#
# Two halves:
#   1. Part 3 coding session: whiteboard bowl, greedy overshoot,
#      and GD vs momentum vs Adam on an ill-conditioned bowl.
#   2. Tutorial exercise: fill in the three trace-diagnosis
#      functions and complete the three-line diagnosis template
#      (pathology, computed proof, remedy with priced setting).

import csv
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent

# --- Part 3: The whiteboard bowl, rebuilt -----------------------
def bowl(p):
    x, y = p
    return x * x + 4 * y * y


def bowl_grad(p):
    x, y = p
    return np.array([2 * x, 8 * y])


# --- Part 3: The ill-conditioned bowl: three methods ------------
def ill(p):
    x, y = p
    return x * x + 25 * y * y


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


# --- Tutorial: trace-diagnosis functions (TODO) -----------------
def diagnose_trace_a():
    """Return (factor, points, losses) for f(x)=x^2, x0=3, lr=1.2, steps 0..3."""
    raise NotImplementedError("Compute Trace A factor, points and losses")


def diagnose_trace_b():
    """Return (curvature_ratio, steep_factor, shallow_factor, checkpoints)
    for f(x,y)=x^2+100y^2, start=(5,1), lr=0.004 at steps 0, 10, 50, 100."""
    raise NotImplementedError("Compute Trace B curvature ratio, factors and checkpoints")


def diagnose_trace_c():
    """Return (factor, x_at_20, loss_at_20, steps_99pct_lr001, steps_99pct_lr01)
    for f(x)=(x-4)^2, x0=0, lr=0.01."""
    raise NotImplementedError("Compute Trace C factor, step-20 state and step counts")


# --- Diagnosis template (complete all three lines per trace) ----
DIAGNOSIS_TEMPLATE = {
    "Trace A": {
        "pathology": "",
        "computed_proof": "",
        "remedy_with_priced_setting": "",
    },
    "Trace B": {
        "pathology": "",
        "computed_proof": "",
        "remedy_with_priced_setting": "",
    },
    "Trace C": {
        "pathology": "",
        "computed_proof": "",
        "remedy_with_priced_setting": "",
    },
}


if __name__ == "__main__":
    for name, losses in [("gd", run_gd()), ("momentum", run_momentum()),
                         ("adam", run_adam())]:
        print(name, round(float(losses[10]), 4), round(float(losses[50]), 6))
    print("Complete diagnose_trace_a/b/c and DIAGNOSIS_TEMPLATE.")
