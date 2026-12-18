# MDS 2.01 — Derivatives, Gradients and Jacobians

Module 2, Calculus for optimisation. Topic 1 of Mathematics for Data
Scientists — The Complete Course (free, on The Architect's AI
Workshop).

Companion repository: https://github.com/ranadhir19/mathematics-for-data-scientists-course

## The idea

Every training loop in machine learning does one thing millions of
times: it asks how the loss would change if each parameter moved a
little, and then moves the parameters a little the other way. The
derivative answers that question for one variable, the gradient
collects the answers for many variables into one arrow — the
direction of steepest ascent, whose negative is the direction a
training step takes — and the Jacobian generalises the same idea to
a transformation with several outputs: a local linear map that says
how every output responds to every input, near one point.

## The four parts

- Part 1, Learning Session: the derivative as a rate at a point, the
  gradient as every partial rate collected into the arrow of
  steepest ascent, and the Jacobian as the same idea for
  transformations with several outputs.
- Part 2, Whiteboard: a two-variable surface's gradient computed by
  hand — direction three, four and rate five at the point one, one —
  then walked downhill once and checked, and its level curves read.
- Part 3, Coding Session: analytic gradients checked against forward
  and central finite differences in NumPy, with the errors measured
  on a quadratic and on a cubic, and a Jacobian's determinant read
  as a local area scaling of five.
- Part 4, Tutorial: three provided losses — a gradient to compute
  and read aloud, a Jacobian with a signed determinant of minus
  nine, and a one-parameter model loss whose single descent step
  lands exactly on its optimum, with the explanation demanded. The
  exercise is in `exercise.md`; the starter code is `starter.py`;
  the worked reference is `reference_solution.py`.

## The fictional teaching surface

A height surface in invented units, h of x and y equals x squared
plus two times y squared plus x. It is not a dataset and claims to
be none: it is the smallest surface on which every idea in the topic
can be computed exactly — its gradient at the point one, one is the
pair three, four, a three-four-five triangle. A second, cubic
function carries the finite-difference error story. Both functions
are invented for this topic.

## Checking the material

Run `python3 validate.py` in this folder — the validator checks that
the required files are present, that the Python artefacts compile,
and that the reference solution prints exactly the numbers the
lessons teach.
