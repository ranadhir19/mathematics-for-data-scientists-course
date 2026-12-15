# MDS 1.01 Tutorial — Express Three Data Tasks as Matrix Operations

From Part 4 of MDS 1.01. For each task: name the operation, compute it
by hand, then make code agree. Two computations, checking each other —
now in your hands. Work all three before reading the reference answers.

Starter code: `starter.py` (the arrays are built; the operations are
yours to write). Reference solution: `reference_solution.py`.

## Provided material

Three fictional applicants are scored on two criteria, held in a
three-by-two matrix: rows one, two; three, four; five, six.

## The three tasks

1. **Weighted totals.** A weighted total weights the first criterion
   by ten and the second by one. Score every applicant at once.
2. **Similarity.** Using that same matrix, how similar is applicant
   one to applicant three?
3. **Rescaling.** A rescaling doubles the first feature and halves
   the second. What happens to the record three, eight?

## Reference answers (verified in NumPy)

1. Weighted totals: the matrix times the weight vector gives
   (12, 34, 56). By hand: 1 times 10 plus 2 times 1 is 12; 3 times 10
   plus 4 times 1 is 34; 5 times 10 plus 6 times 1 is 56. Reading:
   one matrix–vector product scores every applicant at once; each
   output entry is the weighted rule applied to one applicant.
2. Similarity: the dot product of row one (1, 2) with row three
   (5, 6) is 1 times 5 plus 2 times 6, which is 5 plus 12, giving 17.
   Reading: matching criteria, multiplied and added — the Part 2
   operation, now between two records of one dataset.
3. Rescaling: the transformation is the two-by-two matrix with rows
   (2, 0) and (0, one half). Applied to (3, 8) it gives (6, 4).
   Reading: a diagonal matrix rescales each feature on its own — the
   simplest transformation there is, and the seed of the
   feature-scaling every practitioner does before fitting.

**Extension (optional, ungraded):** compute both composition orders
from Part 3 by hand — A after B and B after A — and state in one
sentence why a pipeline that standardises then rotates is not the
same pipeline as one that rotates then standardises.

## Rubric (planning document §6)

- Computational correctness, 30 points: hand and code agree on all
  three tasks.
- Interpretation, 30 points: each answer read back as the data task
  it answers.
- Honesty about limits, 20 points: state one thing a dot product
  does not measure — for example, it grows with the size of the
  entries, so a large score can mean large values rather than close
  agreement.
- Communication, 20 points: operations named in words before
  symbols.

**Pass mark and redo routing:** the pass mark is 70 of 100, with no
criterion below half its points. A submission below the pass mark
redoes only the sections whose criteria fell short: a correctness
shortfall redoes the failed task's computation by hand and in code;
an interpretation shortfall redoes the read-back of the affected
task; an honesty shortfall adds the missing limit statement; a
communication shortfall rewrites the affected answer in words before
symbols. The honesty fail rule stands above the points: a hand–code
disagreement left unnoticed fails the exercise outright, and the redo
is then the whole exercise. When your hand answer and your code
answer disagree, do not average them and do not trust the code by
default — find the step where they part.
