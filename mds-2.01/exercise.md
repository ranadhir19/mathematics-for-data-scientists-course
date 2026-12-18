# MDS 2.01 — Derivatives, Gradients and Jacobians: Tutorial Exercise

The Part 4 (Tutorial) exercise. Work the three tasks before reading
the reference answers below or opening `reference_solution.py`.

Starter code: `starter.py` (the three functions built; the
gradients, Jacobian, step and optimum left blank). Reference
solution: `reference_solution.py`.

## Provided material

The three functions below, the stated descent step of 0.1 for
Task 3, and starter code with the three functions built and the
gradients, Jacobian, step and optimum left blank.

## The tasks

**Task 1 — a gradient and a reading of it.** The function f of x
and y equals x squared times y, plus y cubed, at the point one,
two. Compute its value and its gradient by hand, then in code, and
write one sentence saying what the gradient means at that point —
which input the output is more sensitive to, and by how much.

**Task 2 — a Jacobian and its area price.** The transformation
u equals x plus two y, and v equals x squared minus y, at the
point two, one. Write its Jacobian, evaluate it, and compute its
determinant. Then say what the determinant's sign adds beyond its
size.

**Task 3 — a real model loss in miniature.** A slope m is scored
on two fictional cases: the loss is m minus one, squared, plus
two m minus five, squared. At m equals two, compute the loss and
its derivative by hand. Then take one gradient-descent step of
size zero point one and compute the new loss. Finally, solve for
the slope where the derivative is zero, and compare where your
single step landed with where the optimum is — and say whether
that landing was skill, luck, or arithmetic you can explain.

**Extension (optional, ungraded):** repeat Task 3 with a step of
0.3 and show, in numbers, the step overshooting the optimum and
the loss rising — then state the general rule the two steps
together demonstrate about step size and the derivative's
magnitude near an optimum.

## Reference answers (verified in NumPy)

1. Task 1 — value and gradient: f of one, two is one times two
   plus eight, which is 10. The partial rate with respect to x
   is two x y, which is 4; the partial rate with respect to y
   is x squared plus three y squared, which is one plus twelve,
   which is 13. The gradient is the pair four, thirteen. The
   reading: at this point the output is more than three times
   as sensitive to y as to x — a unit nudge to y moves the
   output about thirteen units, against about four for x — so
   any fitting effort or measurement care belongs on y first.
2. Task 2 — Jacobian and determinant: the outputs at two, one
   are u equals four and v equals three. The Jacobian is one,
   two in the first row and four, minus one in the second: u's
   rates are constant, v's x-rate is two x, which is four at
   this point. The determinant is minus one minus eight, which
   is minus nine. Its size says areas near this point scale by
   about nine; its negative sign adds that the transformation
   locally flips orientation — a fact the size alone hides, and
   the reason a determinant is reported signed, never as an
   absolute value by habit.
3. Task 3 — the model loss: at m equals two the loss is one
   plus one, which is 2. The derivative is two times m minus
   one, plus four times two m minus five: at m equals two that
   is two minus four, which is minus two. A descent step of
   zero point one moves against the derivative: the new slope
   is two plus zero point two, which is two point two, and the
   new loss is one point four four plus zero point three six,
   which is one point eight — down, as the sign promised.
   Setting the derivative to zero gives ten m minus twenty-two
   equals zero, so the optimum is m equals two point two: the
   single step landed exactly on it. That landing is explained
   arithmetic, not a general skill — the loss is a single
   quadratic bowl, its derivative is a straight line, and the
   step happened to match the distance; on a general loss the
   same step would merely improve matters, and claiming more
   would fail this exercise's honesty mark.

## Rubric

- Computational correctness, 30 points: every hand result agrees
  with its code check, including the determinant's sign.
- Interpretation, 30 points: each answer ends in a sentence about
  sensitivity, orientation or training behaviour — a bare number
  earns no interpretation credit.
- Honesty about limits, 20 points: the Task 3 landing is explained
  rather than celebrated, and the learner states one place a
  finite-difference check can mislead, such as a step below the
  rounding floor.
- Communication, 20 points: rates stated in words with their
  points attached — a derivative without its point is an
  unfinished answer.

A hand–code disagreement left unnoticed fails the exercise on
correctness regardless of other marks.

**Pass mark and redo routing:** the four criteria above are scored
in points — correctness 30, interpretation 30, honesty 20,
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
