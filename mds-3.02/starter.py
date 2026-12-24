# MDS 3.02 starter code.
#
# The interval and sample-size functions below are the ones
# from the coding session (Part 3). The three tutorial
# problems are set up with their inputs left blank: fill them
# in, but complete the six-line board template FIRST for each
# problem — estimate, spread, standard error, margin,
# interval, claim sentence. An interval with no claim sentence
# is an unfinished answer in this topic.
#
# Worked the topic's pattern:
#   1. State the estimate and price its wobble by hand.
#   2. Build the interval.
#   3. Only then call the functions and check the two agree.
#   4. Write the claim sentence the interval permits.

import math


def mean_interval(estimate, spread, n, multiplier=1.96):
    """Estimate plus/minus multiplier standard errors.

    The standard error of a mean is the spread divided by the
    square root of the sample size: quadrupling the data halves
    the error, and no cleverness repeals that pricing.
    """
    se = spread / math.sqrt(n)
    margin = multiplier * se
    return se, margin, estimate - margin, estimate + margin


def rate_interval(rate, n, multiplier=1.96):
    """The same interval for an observed rate.

    A rate's spread comes from the rate itself: the standard
    error is the square root of rate times (1 - rate) over n.
    """
    se = math.sqrt(rate * (1 - rate) / n)
    margin = multiplier * se
    return se, margin, rate - margin, rate + margin


def sample_size(spread, margin, multiplier=1.96):
    """The margin formula inverted — and always rounded UP.

    Rounding down buys a margin wider than the one tolerated,
    so a sample size is a ceiling, never a nearest integer.
    Settle this number before the data arrives: a
    stop-when-happy rule is a different, dishonest procedure
    wearing the same interval.
    """
    return math.ceil((multiplier * spread / margin) ** 2)


# --- Problem 1: the checkout claim ------------------------------
# Observed rate 0.12 on 400 checkouts; the team wants to claim
# at least 0.15. Six lines, by hand first:
#   estimate: ______  spread: ______  standard error: ______
#   margin: ______  interval: ______ to ______
#   claim sentence (about the LOWER end): ____________________
p1 = rate_interval(..., ...)
print("Problem 1 (se, margin, low, high):", p1)

# --- Problem 2: the sample size ---------------------------------
# Tolerated margin 1.5 minutes, pilot standard deviation 6.
# Then write the sentence naming why this number is fixed
# before collection, not after.
p2 = sample_size(..., ...)
print("Problem 2 sample size:", p2)

# --- Problem 3: the trap candidate ------------------------------
# Observed 0.64 on 2,500 self-selected readers.
#   estimate: ______  standard error: ______  margin: ______
#   interval: ______ to ______
#   the failure the interval never priced: ____________________
p3 = rate_interval(..., ...)
print("Problem 3 (se, margin, low, high):", p3)
