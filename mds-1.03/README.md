# MDS 1.03 — Eigen, SVD and PCA

Mathematics for Data Scientists — The Complete Course, Module 1 (Linear algebra: the language of data).

One decomposition, three jobs: compression, denoising and embeddings. An eigenvector is a direction a transformation respects — stretched or shrunk, never turned. The singular value decomposition (SVD) extends that idea to any matrix, factoring it into a rotation, a stretch and a second rotation. Principal component analysis (PCA) is SVD applied to a centred dataset: the components are the directions of greatest variance, in order, and the variance each carries is printed on the factorisation itself, so the price of dropping a component is a number, not a guess.

## Contents

- `exercise.md` — the Part 4 tutorial exercise, reference answers and rubric.
- `starter.py` — starter code with the Part 3 PCA build and the tutorial variance array; the blanks are yours to fill.
- `reference_solution.py` — the complete reference solution: eigenvalues by hand checked in code, PCA from SVD cross-checked against the covariance route, priced compression, and the tutorial answers.
- `validate.py` — run `python3 validate.py` to check the reference solution's numbers.

## The fictional teaching dataset

Five fictional workstations in a fictional sensor check, two readings each (temperature deviation, pressure deviation, invented units): (5, 5), (3, 4), (4, 3), (2, 2), (6, 6). Column means are both 4. The first component carries 95 percent of the variance; the second carries 5 percent.

All datasets in this folder are fictional composites created for teaching.
