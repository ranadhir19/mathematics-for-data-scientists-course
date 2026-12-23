# MDS 3.01 starter code.
#
# The Bayes function below is the exact one from the coding
# session (Part 3). The three tutorial problems are set up with
# their inputs left blank: fill them in, but build the count
# table FIRST — in this topic a formula answer with no count
# table in front of it is an unfinished answer.
#
# Worked the board's way:
#   1. Choose a population size (ten thousand or a hundred
#      thousand) and fill in the four counts by hand.
#   2. Read the posterior off the counts.
#   3. Only then call bayes_posterior and check the two agree.

import numpy as np


def bayes_posterior(prevalence, sensitivity, false_positive_rate):
    """P(condition | positive), the coding session's formula."""
    joint = prevalence * sensitivity
    return joint / (joint + (1 - prevalence) * false_positive_rate)


def count_table(population, prevalence, sensitivity,
                false_positive_rate):
    """The four counts for an imagined population.

    Returns (true positives, missed, false positives, cleared).
    Fill in the arithmetic yourself before running it: this
    helper exists so your hand table and the code can certify
    each other, not so the code can replace the table.
    """
    have = population * prevalence
    true_pos = have * sensitivity
    missed = have - true_pos
    clear_pop = population - have
    false_pos = clear_pop * false_positive_rate
    cleared = clear_pop - false_pos
    return true_pos, missed, false_pos, cleared


# --- Problem 1: the fraud detector ------------------------------
# Prevalence 0.002, sensitivity 0.99, false-positive rate 0.01.
# Per hundred thousand transactions, by hand first:
#   fraud: ______  caught: ______  honest: ______
#   falsely flagged: ______  posterior: ______ / ______ = ______
p1 = bayes_posterior(..., ..., ...)
print("Problem 1 posterior:", p1)

# --- Problem 2: the sequential update ---------------------------
# Prior 0.20. Positive first (sensitivity 0.80, false-positive
# rate 0.10), then an independent negative (a negative arrives
# with probability 0.20 from a true case, 0.90 from a non-case).
# The second update starts from the FIRST update's answer.
after_positive = bayes_posterior(..., ..., ...)
after_negative = bayes_posterior(after_positive, ..., ...)
print("Problem 2 posteriors:", after_positive, after_negative)

# --- Problem 3: the trap candidate ------------------------------
# Prevalence 0.001, sensitivity 0.99, false-positive rate 0.01
# (specificity 0.99). Per hundred thousand people, by hand first:
#   have it: ______  caught: ______  do not: ______
#   falsely flagged: ______  posterior: ______ / ______ = ______
# Then write the one sentence you would send back to the vendor.
p3 = bayes_posterior(..., ..., ...)
print("Problem 3 posterior:", p3)
