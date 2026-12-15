"""MDS 1.01 — starter code for the Coding Session and the Tutorial.

The arrays from the lessons are built for you. The operations are left
blank: fill each one in, run the file, and check your output against
your hand computation before you look at reference_solution.py.
Two computations, checking each other — that is the whole course.
"""
import numpy as np

# The fictional teaching dataset from Part 1: hours, quiz score
D = np.array([[2, 80],
              [3, 90],
              [5, 70],
              [4, 85]])

# Part 3, beat 1: ask for the shape, the column sums and the column
# means. Hand figures from Part 1: shape (4, 2); sums 14 and 325;
# means 3.5 and 81.25.
print(D.shape)
# print(D.sum(axis=0))    # your line here
# print(D.mean(axis=0))   # your line here

# The whiteboard taste profiles from Part 2
A_profile = np.array([2, 5, 1])
B_profile = np.array([3, 1, 4])

# Part 3, beat 2: the dot product. The board's number is 15.
# print(A_profile @ B_profile)   # your line here

# The whiteboard matrix and vector from Part 2
M = np.array([[2, 0, 1],
              [1, 3, 0]])
x = np.array([4, 2, 3])

# Part 3, beat 3: the matrix-vector product. The board's answer is
# the vector 11, 10 — rule one, rule two.
# print(M @ x)   # your line here

# Tutorial tasks (Part 4) — the applicant matrix and the weights
applicants = np.array([[1, 2],
                       [3, 4],
                       [5, 6]])
weights = np.array([10, 1])

# Task 1: the weighted totals — one matrix-vector product.
# Task 2: the similarity of applicant one to applicant three — one
# dot product of two rows.
# Task 3: the rescaling that doubles the first feature and halves
# the second, applied to the record 3, 8 — build the two-by-two
# rescaling matrix yourself, then multiply.
# Write your three computations below, one per task.
