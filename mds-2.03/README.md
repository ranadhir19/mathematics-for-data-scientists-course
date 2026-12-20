# MDS 2.03 — Curvature: Taylor, Hessians and Second-Order Intuition

Module 2, Calculus for optimisation. Topic 3 of Mathematics for Data
Scientists — The Complete Course (free, on The Architect's AI
Workshop).

Companion repository: https://github.com/ranadhir19/mathematics-for-data-scientists-course

## The idea

A slope says which way is down; curvature says how far to step, what
terrain you are on, and how long a local picture stays honest. The
Taylor expansion builds that picture to first order (a line) and
second order (a quadratic), and its error is the first term left
out — growing like the square of the distance for the line, like the
cube for the quadratic. In several variables the curvature is the
Hessian, one table of second rates, and its eigenvalues are the
terrain report: all positive, a bowl; mixed signs, a saddle; one
dwarfing the others, a valley where descent crawls. The largest
eigenvalue caps the safe step size, and a second-order step spends
the curvature to arrive in one move where plain descent commutes.

## The four parts

- Part 1, Learning Session: two maps — the line and the quadratic —
  the error named as the first term each map leaves out, and the
  Hessian introduced as the table that reads the terrain.
- Part 2, Whiteboard: a Taylor expansion built to first and second
  order at one point on t cubed plus t, then priced at a tenth, a
  half and one unit away — the quadratic map's errors come out as
  exactly the cube of the distance.
- Part 3, Coding Session: Hessians in NumPy by hand and by finite
  differences — constant on the MDS 2.01 surface, moving on a
  non-quadratic one — and the tilted bowl's eigenvalues pricing a
  step cap of about 0.276, with one Newton step landing exactly on
  the minimum.
- Part 4, Tutorial: three surfaces — a lopsided bowl, a saddle and
  a flat valley — where the learner predicts each optimiser trace
  from the Hessian alone, then runs gradient descent and
  reconciles. The exercise is in `exercise.md`; the starter code
  is `starter.py`; the worked reference is `reference_solution.py`.

## Working rule for this topic

Never ask an optimiser to walk terrain you have not read. The
Hessian is short, the eigenvalues are shorter, and they are cheaper
than a diverged run.
