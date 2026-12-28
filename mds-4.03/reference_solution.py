# MDS 4.03 reference solution — Information Theory Basics:
# Entropy, Cross-Entropy and KL.
#
# Reproduces the Part 3 coding session verbatim (keeping units on
# every printed line), plus the Part 4 tutorial term-by-term
# divergences, 1,000-observation scaling, and perplexity extension.

import math
import numpy as np


# --- Information quantities, in bits unless a line says nats ----
def entropy(p, base=2.0):
    p = np.asarray(p, dtype=float)
    return float(-np.sum(p * np.log(p) / np.log(base)))


def cross_entropy(p, q, base=2.0):
    p = np.asarray(p, dtype=float)
    q = np.asarray(q, dtype=float)
    return float(-np.sum(p * np.log(q) / np.log(base)))


def kl(p, q, base=2.0):
    p = np.asarray(p, dtype=float)
    q = np.asarray(q, dtype=float)
    return float(np.sum(p * np.log(p / q) / np.log(base)))


def kl_terms_nats(p, q):
    p = np.asarray(p, dtype=float)
    q = np.asarray(q, dtype=float)
    return p * np.log(p / q)


def main():
    # --- The whiteboard source and the disagreement, rebuilt ----
    source = [0.5, 0.25, 0.125, 0.125]
    print("source entropy bits", round(entropy(source), 4))           # 1.75
    print("uniform entropy bits", round(entropy([0.25] * 4), 4))      # 2.0

    world = [0.8, 0.2]
    lazy = [0.5, 0.5]
    print("world entropy bits", round(entropy(world), 4))             # 0.7219
    print("cross-entropy bits", round(cross_entropy(world, lazy), 4)) # 1.0
    print("kl world to lazy bits", round(kl(world, lazy), 4))         # 0.2781
    print("kl lazy to world bits", round(kl(lazy, world), 4))         # 0.3219

    # --- Mutual information in one picture ----------------------
    joint = np.array([[0.45, 0.05], [0.05, 0.45]])
    px = joint.sum(axis=1)
    py = joint.sum(axis=0)
    mi = sum(
        joint[i, j] * np.log2(joint[i, j] / (px[i] * py[j]))
        for i in range(2) for j in range(2)
    )
    print("mutual information bits", round(float(mi), 4))             # 0.531

    # --- Cross-entropy inside a classifier (nats from here) -----
    early = np.array([0.5, 0.4, 0.6, 0.3])  # true-class probabilities
    late = np.array([0.8, 0.6, 0.9, 0.4])
    for name, probs in (("early", early), ("late", late)):
        charges = -np.log(probs)  # per-example charge, nats
        print(name, np.round(charges, 4).tolist(),
              "mean nats", round(float(charges.mean()), 4))
    fall = float((-np.log(early)).mean() - (-np.log(late)).mean())
    late_worst = float((-np.log(late)).max())
    print("fall nats", round(fall, 4), "late worst nats", round(late_worst, 4))

    # --- Tutorial: price the difference in nats -----------------
    truth = np.array([0.6, 0.3, 0.1])
    model_a = np.array([0.55, 0.35, 0.10])
    model_b = np.array([0.4, 0.4, 0.2])

    h_truth = entropy(truth, base=math.e)
    terms_a = kl_terms_nats(truth, model_a)
    terms_b = kl_terms_nats(truth, model_b)
    kl_a_nats = float(terms_a.sum())
    kl_b_nats = float(terms_b.sum())
    kl_a_bits = kl(truth, model_a, base=2.0)
    kl_b_bits = kl(truth, model_b, base=2.0)
    ce_a_nats = cross_entropy(truth, model_a, base=math.e)
    ce_b_nats = cross_entropy(truth, model_b, base=math.e)
    diff_nats = kl_b_nats - kl_a_nats
    diff_1000 = 1000.0 * diff_nats

    print("truth entropy nats", round(h_truth, 4))
    print("model_a terms nats", np.round(terms_a, 5).tolist(),
          "kl nats", round(kl_a_nats, 5),
          "kl bits", round(kl_a_bits, 4),
          "ce nats", round(ce_a_nats, 4))
    print("model_b terms nats", np.round(terms_b, 5).tolist(),
          "kl nats", round(kl_b_nats, 4),
          "kl bits", round(kl_b_bits, 4),
          "ce nats", round(ce_b_nats, 4))
    print("diff b_minus_a nats_per_obs", round(diff_nats, 4),
          "nats_per_1000_obs", round(diff_1000, 1))

    # --- Optional extension: perplexity -------------------------
    print("perplexity truth", round(math.exp(h_truth), 2),
          "model_a", round(math.exp(ce_a_nats), 2),
          "model_b", round(math.exp(ce_b_nats), 2))


if __name__ == "__main__":
    main()
