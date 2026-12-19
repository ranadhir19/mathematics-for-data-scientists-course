# MDS 2.02 — The Chain Rule: Backpropagation's Engine: Tutorial Exercise

The Part 4 (Tutorial) exercise. Work the three tasks before reading
the reference answers below or opening `reference_solution.py`.

Starter code: `starter.py` (the Part 3 autodiff with the cube
operation's body left blank, plus the plain-function versions of
Tasks 1 and 3 for the finite-difference cross-checks). Reference
solution: `reference_solution.py`.

## Provided material

The three tasks below, and starter code carrying the Part 3 autodiff
with the cube operation's body left blank, plus the plain-function
versions of Tasks 1 and 3 for the finite-difference cross-checks.

## The tasks

**Task 1 — the longer chain with a fork.** At x equals three,
compute the chain where u is x squared minus one, v is two u plus
four, and the loss is v squared minus u. Give every forward value,
then every gradient, walking backwards link by link, and mark where
the fork at u collects two contributions.

**Task 2 — teach it to cube.** Add a cube operation to the autodiff
— a value raised to the third power — with its backward rule, then
prove it on the function x cubed plus two x at x equals two, against
both the hand derivative and a central finite difference.

**Task 3 — the branching graph.** Two inputs, a equals two and b
equals three. Let p be their sum and q their product, and the loss p
squared plus q. Compute the loss, then the gradient with respect to
each input, by the graph. Each input reaches the loss by two paths,
so each gradient is a sum — if either of yours is a single term, a
path has been dropped.

**Extension (optional, ungraded):** add a reciprocal operation (one
divided by a value) to the autodiff, state its backward rule in words
before coding it, and prove it on one function of your own choosing
by both routes used in Task 2.

## Reference answers

1. **Task 1 — the longer chain with a fork:** forward, u is nine
   minus one, which is 8; v is two times eight plus four, which is
   20; the loss is four hundred minus eight, which is 392. Backward:
   the loss with respect to v is two v, which is 40. The loss with
   respect to u collects two contributions: through v, forty times
   two, which is 80; directly, minus one — total 79. The loss with
   respect to x is seventy-nine times two x, which is seventy-nine
   times six: 474. A learner who reports 480 has dropped the direct
   contribution — the planted error this task exists to catch.
2. **Task 2 — the cube operation, proved:** the backward rule for a
   cube passes the incoming gradient scaled by three times the value
   squared. On x cubed plus two x at x equals two: the value is eight
   plus four, which is 12; the autodiff gradient is three times four
   plus two, which is 14, matching the hand derivative exactly. A
   central finite difference at step zero point zero zero one gives
   fourteen plus about one millionth — agreement to the precision the
   check can offer, and unlike the quadratic case it is not exact,
   which the learner must state to earn the honesty mark.
3. **Task 3 — the branching graph:** p is five and q is six, so the
   loss is twenty-five plus six, which is 31. The gradient with
   respect to a: through p, two times five times one, which is ten;
   through q, the other input's value, three — total 13. The
   gradient with respect to b: through p, ten; through q, the other
   input's value, two — total 12. The two gradients differ because
   the product path prices each input at the other input's value; a
   symmetric-looking graph with asymmetric gradients is correct here,
   and saying why is the interpretation mark.

## Rubric

Computational correctness 30 percent (every forward value and
gradient agrees with its second route — expansion, hand derivative or
finite difference — and the Task 1 fork is summed, not dropped);
interpretation 30 percent (each answer ends in a sentence about what
the gradient says — which path dominates, why the two Task 3
gradients differ); honesty about limits 20 percent (the Task 2
finite-difference agreement is stated as approximate with its size,
not as exact, and the learner names one graph shape their autodiff
still cannot handle, such as an operation used twice in one
expression without care for shared nodes); communication 20 percent
(forward values and gradients are reported as a pair for every node —
a gradient without the forward values it was priced at is an
unfinished answer). A hand–code disagreement left unnoticed fails
the exercise on correctness regardless of other marks.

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
