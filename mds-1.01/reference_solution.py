"""MDS 1.01 — reference solution.

Every number printed here was first computed by hand in the lessons;
this file is the second computation, checking the first. Run it and
compare line by line with Parts 2 and 3 and with the Tutorial answers
in exercise.md.
"""
import numpy as np

# The fictional teaching dataset from Part 1: hours, quiz score
D = np.array([[2, 80],
              [3, 90],
              [5, 70],
              [4, 85]])
print(D.shape)          # (4, 2) — 4 records, 2 features
print(D.sum(axis=0))    # [ 14 325] — the hand column sums
print(D.mean(axis=0))   # [ 3.5  81.25] — the hand column means

# The whiteboard dot product, Part 2
A_profile = np.array([2, 5, 1])
B_profile = np.array([3, 1, 4])
print(A_profile @ B_profile)   # 15 — the board's number

# The whiteboard matrix-vector product, Part 2
M = np.array([[2, 0, 1],
              [1, 3, 0]])
x = np.array([4, 2, 3])
print(M @ x)            # [11 10] — rule one, rule two

# Preview from Part 3: composition does not commute
A = np.array([[1, 2],
              [0, 1]])
B = np.array([[3, 0],
              [1, 2]])
print(A @ B)            # [[5 4] [1 2]]
print(B @ A)            # [[3 6] [1 4]] — a different matrix

# Tutorial Task 1: weighted totals score every applicant at once
applicants = np.array([[1, 2],
                       [3, 4],
                       [5, 6]])
weights = np.array([10, 1])
print(applicants @ weights)        # [12 34 56]

# Tutorial Task 2: similarity of applicant one to applicant three
print(applicants[0] @ applicants[2])   # 17

# Tutorial Task 3: rescale — double the first feature, halve the second
S = np.array([[2, 0],
              [0, 0.5]])
record = np.array([3, 8])
print(S @ record)                  # [6. 4.]
