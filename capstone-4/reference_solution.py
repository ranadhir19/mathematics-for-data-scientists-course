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

def project(w, b):
    n = np.hypot(w, b)
    if n > RADIUS:
        return w * RADIUS / n, b * RADIUS / n
    return w, b

print("start loss and gradient", loss_and_grad(0.0, 0.0)[:3])
# loss about 0.6931 (the coin-flip price), gradient (-0.875, 0.0)

# ---- Optimiser 1: projected gradient descent, step 0.5 ----------
w = b = 0.0
for step in range(301):
    loss, gw, gb, _ = loss_and_grad(w, b)
    if step in (1, 10, 50):
        print("GD step", step, "loss", round(loss, 4),
              "w", round(w, 4), "b", round(b, 4))
    w, b = project(w - 0.5 * gw, b - 0.5 * gb)
loss, gw, gb, p = loss_and_grad(w, b)
print("GD final", round(w, 4), round(b, 4), "loss", round(loss, 4),
      "norm", round(np.hypot(w, b), 4))
mu = -(gw * w + gb * b) / (2 * (w * w + b * b))
print("gradient at the optimum", round(gw, 4), round(gb, 4),
      "multiplier", round(mu, 4))

# ---- Optimiser 2: projected Adam, step 0.1 -----------------------
w = b = 0.0
mw = mb = vw = vb = 0.0
for t in range(1, 301):
    loss, gw, gb, _ = loss_and_grad(w, b)
    mw = 0.9 * mw + 0.1 * gw
    mb = 0.9 * mb + 0.1 * gb
    vw = 0.999 * vw + 0.001 * gw * gw
    vb = 0.999 * vb + 0.001 * gb * gb
    w -= 0.1 * (mw / (1 - 0.9 ** t)) / (np.sqrt(vw / (1 - 0.999 ** t)) + 1e-8)
    b -= 0.1 * (mb / (1 - 0.9 ** t)) / (np.sqrt(vb / (1 - 0.999 ** t)) + 1e-8)
    w, b = project(w, b)
loss_a, *_ = loss_and_grad(w, b)
print("Adam final", round(w, 4), round(b, 4), "loss", round(loss_a, 4))

# ---- The starter code's defect, priced ---------------------------
def clip_square(w, b):   # the starter helper: a square, not a circle
    return np.clip(w, -RADIUS, RADIUS), np.clip(b, -RADIUS, RADIUS)

w = b = 0.0
for step in range(300):
    loss, gw, gb, _ = loss_and_grad(w, b)
    w, b = clip_square(w - 0.5 * gw, b - 0.5 * gb)
loss_t, *_ = loss_and_grad(w, b)
print("starter final", round(w, 4), round(b, 4),
      "norm", round(np.hypot(w, b), 4), "loss", round(loss_t, 4))
# norm about 1.118: outside the budget. The lower loss is the
# price of the violation, not a result.

# ---- The information-theoretic reading ---------------------------
loss, gw, gb, p = loss_and_grad(0.953146, -0.302511)
charges = -(Y * np.log(p) + (1 - Y) * np.log(1 - p))
print("final loss nats", round(loss, 4), "bits", round(loss / np.log(2), 4),
      "perplexity", round(np.exp(loss), 4))
print("gain over coin flip", round(np.log(2) - loss, 4),
      "accuracy", np.mean((p >= 0.5) == (Y == 1)),
      "worst charge", round(charges.max(), 4))
