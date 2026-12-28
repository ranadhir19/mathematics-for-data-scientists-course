# MDS 4.03 starter code — Information Theory Basics:
# Entropy, Cross-Entropy and KL.
#
# Unit convention: bits use base 2 and nats use natural log (e).
# Keep the unit attached to every printed quantity.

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
    """KL divergence from truth p to model q, in the unit set by base."""
    # TODO: compute sum(p * log(p / q) / log(base))
    raise NotImplementedError("Implement KL divergence from p to q")


def kl_terms_nats(p, q):
    """Return the per-outcome terms p_i * ln(p_i / q_i) in nats."""
    # TODO: compute the term-by-term vector in nats
    raise NotImplementedError("Implement term-by-term KL in nats")


# --- Tutorial distributions (fictional) -------------------------
TRUTH = np.array([0.6, 0.3, 0.1])
MODEL_A = np.array([0.55, 0.35, 0.10])
MODEL_B = np.array([0.4, 0.4, 0.2])

# --- Pricing template (complete all four lines) -----------------
PRICING_TEMPLATE = {
    "term_by_term_divergence_nats": {
        "model_a_truth_to_model": "",
        "model_b_truth_to_model": "",
    },
    "difference_nats_per_observation": "",
    "difference_scaled_to_1000_observations_nats": "",
    "matters_or_not_verdict_with_reason": "",
}


if __name__ == "__main__":
    source = [0.5, 0.25, 0.125, 0.125]
    print("source entropy bits", round(entropy(source), 4))
    print("uniform entropy bits", round(entropy([0.25] * 4), 4))
    print("Complete kl(...), kl_terms_nats(...), and PRICING_TEMPLATE.")
