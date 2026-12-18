# MDS Capstone 1 — Least Squares and PCA from Scratch

Module 1 capstone of Mathematics for Data Scientists — The Complete
Course (free, on The Architect's AI Workshop), closing Module 1,
Linear algebra: the language of data.

Companion repository: https://github.com/ranadhir19/mathematics-for-data-scientists-course

## The idea

Modules earn their keep when the pieces are assembled without a
library doing the assembling. This capstone implements least squares
twice — once through the normal equations and once through a QR or
SVD route — and PCA from an SVD, validates every from-scratch result
against the library result on provided data, and writes up where the
from-scratch versions are numerically weaker and why.

## The two videos

- Video 1, the Brief: the capstone stated in full — the rules, the
  two datasets, the fair warning about one deliberate defect, and
  what counts as done.
- Video 2, the Walkthrough: the complete reference solution, the
  defect found by cross-check, and the honesty write-up.

## The fictional teaching datasets

Dataset A: six fictional days at a fictional bakery pop-up — extra
staff 0 to 5, rainy periods 1, 0, 2, 1, 0, 2, trays sold 1, 7, 10,
14, 16, 15. The fit is 4 plus 3 per extra staff member minus 1 per
rainy period; residuals minus 2, 0, 2, 2, 0, minus 2.

Dataset B: six fictional courier shifts with three invented
composite scores each. Column means are exactly 5, 4 and 2; centred
component variances are about 5.01, 0.85 and 0.14.

Both datasets are fictional composites created for teaching.

## Files

- `exercise.md` — the brief, deliverables and rubric.
- `starter.py` — data loading, validation harness, and a PCA helper
  containing the single planted defect.
- `reference_solution.py` — the complete reference solution.
- `validate.py` — checks the material.

## Checking the material

Run `python3 validate.py` in this folder.
