# MDS Capstone 4 starter code.
#
# The provided problem: a fictional rental scooter fleet, eight
# trips, a logistic model under a radius-one size budget. See
# exercise.md for the full brief.
#
# WARNING, given fairly: the starter code contains a defect in
# how it handles the constraint. Verify that the constraint
# handler does what it claims — that check is the capstone's
# first graded act. A submission whose final model breaks the
# budget has not finished, however good its loss looks.
#
# Your tasks (see exercise.md):
#   1. Show what clip_square actually computes, exhibit a point
#      where it and true projection disagree, and write the
#      corrected projection.
#   2. Run both traces from the shared start (0, 0), 300 steps.
#   3. Feasibility-check each final model against the radius.
#   4. Read the multiplier at the winning optimum.
#   5. Read the final loss as information (in your report).

import numpy as np

# ---- The provided problem: fictional rental scooter fleet -------
# x: trip distance, standardised; y: 1 if the scooter came back
# needing an inspection, else 0. Eight trips: a teaching set.
X = np.array([-3., -2., -1., 0., 1., 2., 3., 4.])
Y = np.array([0., 0., 0., 1., 0., 1., 1., 1.])
RADIUS = 1.0          # the size budget, fixed before training


def loss_and_grad(w, b):
    p = 1.0 / (1.0 + np.exp(-(w * X + b)))
    loss = np.mean(-(Y * np.log(p) + (1 - Y) * np.log(1 - p)))
    dz = (p - Y) / len(Y)
    return loss, np.sum(dz * X), np.sum(dz), p


def clip_square(w, b):
    """The starter constraint helper, as handed over. It claims
    to keep the pair inside the circle of radius one. Check that
    claim before you trust it."""
    return np.clip(w, -RADIUS, RADIUS), np.clip(b, -RADIUS, RADIUS)


def project(w, b):
    """TODO (task 1): the corrected projection onto the circle of
    radius one — scale the whole pair back to length one,
    direction unchanged, and only when it is outside."""
    raise NotImplementedError("task 1: project onto the circle")


def run_gd(project_fn, steps=300):
    """Gradient descent, step 0.5, from the shared start (0, 0),
    with the given constraint handler applied after every step."""
    w = b = 0.0
    for _ in range(steps):
        _, gw, gb, _ = loss_and_grad(w, b)
        w, b = project_fn(w - 0.5 * gw, b - 0.5 * gb)
    return w, b


if __name__ == "__main__":
    print("start loss and gradient", loss_and_grad(0.0, 0.0)[:3])
    w, b = run_gd(clip_square)
    loss, *_ = loss_and_grad(w, b)
    print("starter final", round(w, 4), round(b, 4),
          "norm", round(np.hypot(w, b), 4), "loss", round(loss, 4))
