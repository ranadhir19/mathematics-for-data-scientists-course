"""Introduction coding beats for Mathematics for Data Scientists.

Both beats reproduce the hand computations from the Introduction exactly.
Beat 1: mean of 70, 80, 90, 100 is 85 (sum 340).
Beat 2: dot product (4, 0, 2) with (1, 3, 1) is 6.
Exercise check: (1, 4, 2) with (2, 1, 3) is 12.
"""
import numpy as np

scores = np.array([70, 80, 90, 100])  # a fictional teaching example
print(scores.sum(), scores.mean())    # 340  85.0 — the hand result, checked

a = np.array([4, 0, 2])   # one record, three features
b = np.array([1, 3, 1])   # a second record
print(a @ b)              # 6 — the hand computation, checked

exercise_a = np.array([1, 4, 2])
exercise_b = np.array([2, 1, 3])
print(exercise_a @ exercise_b)  # 12

assert scores.sum() == 340 and scores.mean() == 85.0
assert a @ b == 6
assert exercise_a @ exercise_b == 12
print("OK: hand and code agree")
