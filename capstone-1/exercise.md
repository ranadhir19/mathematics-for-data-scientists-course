# MDS Capstone 1 — Least Squares and PCA from Scratch

The Module 1 capstone brief, from Video 1 (the Brief). Attempt it
before watching Video 2 (the Walkthrough).

Starter code: `starter.py` (data loading, validation harness, and a
PCA helper containing one deliberate defect). Reference solution:
`reference_solution.py`.

## Provided material

Datasets A and B exactly as below; starter code implementing the
data loading, the validation harness (which calls the library
referee and prints agreements), and a PCA helper containing the
single planted defect (no centring); a skeleton write-up file with
the honesty question printed at the top.

**Dataset A (least squares).** Six fictional days at a fictional
bakery pop-up. Extra staff 0, 1, 2, 3, 4, 5; rainy periods 1, 0, 2,
1, 0, 2; trays sold 1, 7, 10, 14, 16, 15.

**Dataset B (PCA).** Six fictional courier shifts, three invented
composite scores each — route, stops and climb — with rows 7, 5, 3;
4, 5, 1; 5, 3, 2; 3, 2, 2; 7, 6, 3; 4, 3, 1.

## Required deliverables

1. Least squares by the normal equations and by a QR or SVD route,
   on Dataset A, with the residual-orthogonality check printed.
2. PCA from SVD on Dataset B, cross-checked against the covariance
   eigendecomposition, with variance shares and a priced
   two-component compression (reconstruction error counted
   directly, not only inferred from the shares).
3. The validation output: every from-scratch result beside the
   library referee's result on both datasets.
4. The honesty write-up (about 200-300 words): where the
   from-scratch versions are numerically weaker and why — the
   expected substance is the Gram matrix squaring the condition
   number (your own two condition numbers quoted), plus one further
   weakness you found or can defend.

## Rules

No library solvers in your implementation: no least-squares
routine, no ready-made PCA. Matrix multiplication, transposes, and
a raw factorisation — a QR or an SVD — are your allowed tools. The
library is allowed only as the referee that checks your work.

## Reference answers (verified in NumPy)

Dataset A fit 4, 3, minus 1 by all three routes; predictions 3, 7,
8, 12, 16, 17; residuals minus 2, 0, 2, 2, 0, minus 2, orthogonal
to the design; squared residual sum 16 of a total 165.5, about
90.33 percent accounted for; condition numbers about 6.99 (design)
and 48.85 (Gram matrix). Dataset B means 5, 4, 2; centred component
variances about 5.0095, 0.8517, 0.1387 (total 6); shares about
83.49, 14.20, 2.31 percent, running total about 97.69 percent at
two components; reconstruction squared errors about 4.9524 (one
component) and 0.6937 (two) of a total squared size of 30. The
trap's uncorrected figure is a first share of about 98.34 percent.

## Rubric

- Computational correctness, 30 points: both fits and the PCA agree
  with the referee; the trap caught and corrected, or the
  disagreement at minimum flagged and investigated — an unnoticed
  98.34 percent reported as the answer fails this criterion
  outright.
- Interpretation, 30 points: coefficients read in the dataset's own
  terms — trays per staff member, trays per rainy period — and
  variance shares read as priced keep/drop decisions.
- Honesty about limits, 20 points: the write-up names the
  condition-squaring cost with your own numbers, and states one
  thing the fitted model cannot claim.
- Communication, 20 points: the submission can be audited end to
  end by a practitioner who was not in the room.

**Pass mark and redo routing:** the four criteria are scored in
points — correctness 30, interpretation 30, honesty 20,
communication 20 — for a total of 100. The pass mark is 70 of 100,
with no criterion below half its points. A submission below the
pass mark redoes only the sections whose criteria fell short: a
correctness shortfall redoes the failed task's computation by hand
and in code; an interpretation shortfall redoes the read-back of
the affected task; an honesty shortfall adds the missing limit
statement; a communication shortfall rewrites the affected answer
in words before symbols. The honesty fail rule stands above the
points: a hand-code disagreement left unnoticed fails the exercise
outright, and the redo is then the whole exercise.
