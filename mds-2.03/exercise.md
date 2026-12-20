# MDS 2.03 — Curvature: Taylor, Hessians and Second-Order Intuition: Tutorial Exercise

The Part 4 (Tutorial) exercise. For each surface: predict from the
Hessian alone, in writing, before any code runs. Then run plain
gradient descent, and reconcile — where the trace matches the
prediction, say why; where it surprises, the reconciliation is the
answer, not an embarrassment to edit out.

Starter code: `starter.py` (a plain gradient-descent loop with the
prediction sheet left blank, plus the finite-difference Hessian
from Part 3 for cross-checking the hand Hessians). Reference
solution: `reference_solution.py`.

## Provided material

The three surfaces below with their starting points and step
sizes, starter code carrying a plain gradient-descent loop with
the prediction sheet left blank, and the finite-difference Hessian
from Part 3 for cross-checking the hand Hessians.

## The tasks

**Surface 1 — the lopsided bowl.** f of x and y equals x squared
plus nine y squared, started at (9, 1), run at step 0.05.

**Surface 2 — the saddle.** f of x and y equals x squared minus
four y squared, started at (1, 0.1), run at step 0.1.

**Surface 3 — the flat valley.** f of x and y equals x squared
plus 0.01 y squared, started at (1, 10), run at step 0.5.

For each: compute the Hessian, read its eigenvalues, state the
terrain, state the step cap, and predict the shape of the trace —
which coordinate moves fast, which crawls, which grows, and
roughly how the value behaves. Then run each for five steps and
lay the trace beside the prediction.

**Extension (optional, ungraded):** for Surface 1, find by
experiment the largest step at which the run still converges, and
compare it with the predicted cap of two over eighteen; then
state, in one sentence, why the experimental boundary sits where
the eigenvalue said it would.

## Reference answers

1. **Surface 1 — the lopsided bowl:** Hessian diagonal 2, 18;
   eigenvalues 2 and 18, both positive — a bowl, nine times as
   curved in y as in x, condition number 9. Step cap: two over
   eighteen, about 0.111, so step 0.05 is safe. Prediction: y
   collapses fast — each step multiplies y by 0.1 — while x
   crawls, multiplied by 0.9 each step; the trace is an L, not a
   diagonal. Run, from (9, 1): the value runs 90 at the start,
   then 65.7 and 53.145, almost all of the early fall from y
   dying; after five steps the point is about (5.31441, 0.00001)
   and the remaining value, about 28.2430, is nearly all x's slow
   coordinate. Planted variant: at step 0.12, above the cap, y no
   longer decays — it flips sign and grows by a factor of 1.16
   each step (1, minus 1.16, 1.3456) while x still shrinks:
   divergence in one coordinate only.
2. **Surface 2 — the saddle:** Hessian diagonal 2, minus 8;
   eigenvalues of opposite sign — a saddle at the origin, a
   minimum along x and a maximum along y. Step cap along x is
   two over two, one, so step 0.1 is safe there, and no step size
   makes descent converge to the saddle from a generic start:
   prediction — x shrinks by a factor of 0.8 each step while y
   grows by a factor of 1.8, and the value, starting positive,
   crosses zero and plunges. Run, from (1, 0.1): step values
   0.96, 0.5104, minus 0.010304 at step two — the crossing — then
   minus 1.09834496 and minus 4.2402120704 by step four, with y
   at about 1.05 and still growing each step. Gradient descent
   did exactly what it promises — it went downhill — and the
   saddle is downhill in the y direction without limit.
3. **Surface 3 — the flat valley:** Hessian diagonal 2, 0.02;
   eigenvalues 2 and 0.02, condition number 100. Step cap two
   over two, one, so step 0.5 is safe — and is the largest
   sensible step for x, which it solves in exactly one step.
   Prediction: x lands on zero at step one and stays; y is
   multiplied by 0.99 each step — after five steps still about
   9.51 of its starting ten, and after fifty steps still about
   6.05, with the value stuck near 0.366, almost all of it y's
   unpaid bill. Nothing diverged and nothing oscillated; the run
   simply has a time constant — about a hundred steps to shrink
   y by a factor of e — set entirely by the small eigenvalue.

## Rubric

Computational correctness 30 percent (every Hessian and eigenvalue
agrees with the finite-difference cross-check; every traced value
matches the reference run at the stated step sizes); interpretation
30 percent (each prediction is written before the run and names the
terrain, the fast and slow coordinates, and the step cap; each
reconciliation explains the trace from the eigenvalues, not from
the plot); honesty about limits 20 percent (the Surface 2 answer
states that no step size fixes a saddle, and the Surface 3 answer
states its time constant as a number of steps rather than calling
the run converged); communication 20 percent (prediction and trace
are reported side by side for every surface — a trace presented
without its prior prediction is an unfinished answer). A
hand–code disagreement left unnoticed fails the exercise on
correctness regardless of other marks.

**Pass mark and redo routing:** the four criteria above are scored
in points - correctness 30, interpretation 30, honesty 20,
communication 20 - for a total of 100. The pass mark is 70 of 100,
with no criterion below half its points. A submission below the pass
mark redoes only the sections whose criteria fell short: a
correctness shortfall redoes the failed task's computation by hand
and in code; an interpretation shortfall redoes the read-back of the
affected task; an honesty shortfall adds the missing limit statement;
a communication shortfall rewrites the affected answer in words
before symbols. The honesty fail rule stands above the points: a
hand-code disagreement left unnoticed fails the exercise outright,
and the redo is then the whole exercise.
