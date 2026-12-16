# MDS 1.02 — Systems, Least Squares and Projections

Module 1, Linear algebra: the language of data. Topic 2 of Mathematics
for Data Scientists — The Complete Course (free, on The Architect's AI
Workshop).

Companion repository: https://github.com/ranadhir19/mathematics-for-data-scientists-course

## The idea

More measurements than model settings is the normal state of data
work. Least squares answers it geometrically: the fitted values are
the projection of the data onto the model's plane, the residual is
perpendicular to that plane, and the residual pattern is diagnostic
evidence — a bowed pattern indicts the model class, one violent gap
indicts a point. This topic computes a complete fit by hand on small
numbers, then checks every number in Python and NumPy, because in
this course the hand result and the code result must agree.

## The four parts

- Part 1, Learning Session: why real data work is overdetermined,
  what least squares optimises, and why the fit is a projection with
  a perpendicular residual.
- Part 2, Whiteboard: a single projection and then a three-point
  least-squares fit computed in full through the normal equations,
  verified by two orthogonality checks.
- Part 3, Coding Session: the library solver against the hand fit,
  number for number, and an honest account of why libraries avoid
  the normal equations.
- Part 4, Tutorial: three misfit datasets to diagnose from their
  residuals — when the model class is at fault, and when a single
  point is. The exercise is in `exercise.md`; the starter code is
  `starter.py`; the worked reference is `reference_solution.py`.

## The fictional teaching dataset

A fictional bench calibration: an input setting x of 0, 1 and 2, and
a measured response y of 3, 2 and 7. No straight line passes through
all three points, so the system is overdetermined. The least-squares
fit is intercept 2, slope 2; predictions 2, 4, 6; residuals 1, −2, 1;
the sum of squared residuals is 6. It is a fictional composite
created for teaching.

## Checking the material

Run `python3 validate.py` in this folder — the validator checks that
the required files are present, that the Python artefacts compile,
and that the reference solution prints exactly the numbers the
lessons teach.
