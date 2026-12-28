# MDS Capstone 3 starter code.
#
# The provided data export for the fictional tool-lending library
# study (44 rows), the study registration, and skeletons for the
# five required sections. See exercise.md for the full brief.
#
# WARNING, given fairly: the data file you are handed contains a
# defect this module has taught you to hunt for. A study that
# never checks what it was handed has not started. The cleaning
# step is the capstone's first graded act.
#
# Your tasks (see exercise.md):
#   1. Clean the export: one row per loan, cleaning shown.
#   2. Estimates with intervals (group means, difference, on-time).
#   3. The registered test, exactly as registered below.
#   4. The regression read as inference.
#   5. The limitations section (in your report, not this file).

import numpy as np
from scipy import stats

# ---- The study registration (fixed BEFORE the outcome column --
# is opened): null of equal group means for minutes late; pooled
# two-sample t statistic; two-sided level 0.05; sample size fixed
# at 20 loans per group; primary outcome minutes late, on-time
# rate as the stated secondary summary.

# ---- The provided data: fictional tool-lending library ---------
# (loan_id, reminder 1/0, minutes late [negative = early], km)
ROWS = [
    ("R-01", 1, -10, 2.7), ("R-02", 1, -5, 0.6),
    ("R-03", 1, 0, 2.2), ("R-04", 1, -2, 1.4),
    ("R-05", 1, 3, 1.8), ("R-06", 1, -8, 3.9),
    ("R-07", 1, -1, 2.9), ("R-08", 1, 0, 4.5),
    ("R-09", 1, 5, 1.0), ("R-10", 1, -4, 3.5),
    ("R-11", 1, -6, 4.4), ("R-12", 1, 2, 3.0),
    ("R-13", 1, -3, 1.9), ("R-14", 1, 0, 1.0),
    ("R-15", 1, -7, 0.5), ("R-16", 1, 1, 3.5),
    ("R-17", 1, -2, 3.9), ("R-18", 1, -9, 3.4),
    ("R-19", 1, 0, 2.3), ("R-20", 1, 4, 1.3),
    ("C-01", 0, 5, 0.4), ("C-02", 0, 12, 0.8),
    ("C-03", 0, 0, 4.1), ("C-04", 0, 8, 4.4),
    ("C-05", 0, 20, 2.6), ("C-06", 0, -2, 3.9),
    ("C-07", 0, 15, 2.8), ("C-08", 0, 3, 1.4),
    ("C-09", 0, 9, 4.3), ("C-10", 0, 25, 3.1),
    ("C-11", 0, 6, 1.1), ("C-12", 0, 11, 1.1),
    ("C-13", 0, -1, 2.1), ("C-14", 0, 18, 3.4),
    ("C-15", 0, 4, 1.9), ("C-16", 0, 7, 2.3),
    ("C-17", 0, 14, 3.5), ("C-18", 0, 2, 3.8),
    ("C-19", 0, 10, 1.2), ("C-20", 0, 22, 2.3),
    # The export defect: four loans exported a second time.
    ("R-07", 1, -1, 2.9), ("R-13", 1, -3, 1.9),
    ("C-04", 0, 8, 4.4), ("C-18", 0, 2, 3.8),
]
print("rows in the export:", len(ROWS))              # 44


def clean(rows):
    """TODO (task 1): return one row per loan, keeping the first
    copy of each loan identifier. Show how the defect was found."""
    raise NotImplementedError("task 1: deduplicate on loan_id")


def estimates(rem, ctl):
    """TODO (task 2): group means, the difference with its 95
    percent interval, and the on-time rates with the gap's
    interval. Every estimate ships with its interval."""
    raise NotImplementedError("task 2: estimates with intervals")


def registered_test(rem, ctl):
    """TODO (task 3): the registered pooled two-sample t test,
    two-sided, level 0.05 — exactly as registered, not a test
    chosen after the outcome was seen."""
    raise NotImplementedError("task 3: the registered test")


def regression(loans):
    """TODO (task 4): minutes late on the reminder indicator and
    distance, every coefficient with its standard error and
    interval, read as inference."""
    raise NotImplementedError("task 4: regression as inference")


if __name__ == "__main__":
    loans = clean(ROWS)
    print("loans after deduplication:", len(loans))
