# MDS Capstone 4 — Optimise Something Real (the course capstone)

Module 4 taught convexity and gradient methods, constraints and
multipliers, and the information reading of a loss; this capstone
makes you run all three on one provided training problem, end to
end: implement and compare at least two optimisers, handle the
constraint explicitly, and report the information-theoretic
reading of the final model's loss.

## The provided problem (fictional)

A fictional rental scooter fleet and a teaching set of eight
trips: one standardised feature (trip distance from the fleet
average) and one outcome (whether the scooter came back needing
an inspection; four of eight did). The model is a logistic
classifier with two numbers to learn, a weight and an intercept,
trained on cross-entropy — under a hard design rule fixed before
training: the pair must sit inside the circle of radius one (a
size budget). The unconstrained optimum sits at length about
1.434 with loss about 0.3129 nats, so the budget genuinely binds.

Both optimisers start at the same point, (0, 0), and run under
the same constraint, imposed by projection after every step.

## Provided material

- `starter.py` — the problem and a constraint helper. The helper
  contains a defect, unannounced in this brief beyond the
  standing instruction to verify that the constraint handler does
  what it claims.
- `writeup_template.md` — the skeleton report file, with the
  five required sections in order (constraint handling, traces,
  feasibility, multiplier, information reading and limitations).
- `reference_solution.py` — the complete reference solution.
  Attempt the capstone first; the walkthrough video solves it
  openly.

## Required deliverables

1. The constraint handling, shown: what the starter helper
   actually computes, a point where it and true projection
   disagree, and the corrected projection.
2. The two traces from the shared start (projected gradient
   descent, step 0.5; projected Adam, step 0.1), losses and
   parameter pairs at the stated checkpoints, 300 steps each.
3. A feasibility check on each final model: its length, stated
   against the radius — a final model longer than one fails
   the capstone on correctness, whatever its loss.
4. The multiplier reading at the winning optimum: the gradient
   there (non-zero, because the constraint is active), the
   multiplier computed from it, and the price stated in words
   as a local rate.
5. The information-theoretic reading and limitations (about
   200–300 words): the final loss in nats and bits against the
   coin-flip baseline, its perplexity, the accuracy and worst
   single charge, and what the study cannot show — the teaching
   set's size, the budget as a design decision, the optimiser
   verdict's scope.

## Reference answers (verified by computation)

Start loss exactly the coin-flip price ln 2, about 0.6931 nats;
start gradient exactly (minus 0.875, 0). Projected gradient
descent: step 1 (0.4375, 0), loss about 0.4326; step 10 about
(0.9818, minus 0.1901) on the circle, loss about 0.3278; step 50
about (0.9534, minus 0.3017), loss about 0.3263; final (0.9531,
minus 0.3025), length exactly 1, loss about 0.326254 nats.
Gradient at the optimum about (minus 0.0689, plus 0.0219);
multiplier about 0.0361 nats per unit of radius, locally.
Projected Adam: on the circle by about step 10 (loss about
0.3296), final about (0.8955, minus 0.4450), loss about 0.329415
nats — about 0.0032 nats behind gradient descent. The starter
helper's run: final (1, minus 0.5), length about 1.118034, loss
about 0.321033 nats — infeasible, and its apparent win is the
violation's price. Unconstrained optimum about (1.2823, minus
0.6411), length about 1.433648, loss about 0.312881 nats.
Information reading of the feasible optimum: 0.326254 nats is
about 0.4707 bits; gain over the coin-flip baseline about
0.366893 nats per trip; perplexity about 1.3858 against the
baseline's 2; accuracy 6 of 8 (0.75) at the one-half threshold;
worst single charge about 1.0705 nats.

## Rubric

Computational correctness 30 percent (the corrected projection
is the circle's, not the square's; each final model's length is
checked and at most one — an infeasible final model fails this
criterion outright; hand and code agree on the traces and the
multiplier); interpretation 30 percent (the multiplier is read
as a local price in nats per unit of radius, never as a global
exchange rate; the Adam result is stated at this problem's
scope; the loss is read against the coin-flip baseline, not in
isolation); honesty about limits 20 percent (the limitations
name the teaching set's size, the budget as a chosen design
decision, and the verdict's scope, each tied to the fact that
creates it); communication 20 percent (the report can be audited
end to end: constraint handling, traces, feasibility, multiplier
and information reading agree with each other and with the
numbers the code prints).

**Pass mark and redo routing:** the four criteria above are
scored in points — correctness 30, interpretation 30, honesty
20, communication 20 — for a total of 100. The pass mark is 70
of 100, with no criterion below half its points. A submission
below the pass mark redoes only the sections whose criteria fell
short: a correctness shortfall redoes the affected section's
computation by hand and in code; an interpretation shortfall
redoes the read-back of the affected quantity; an honesty
shortfall adds the missing limitation; a communication shortfall
rewrites the affected section so the report can again be audited
end to end. The feasibility rule stands above the points: an
infeasible final model fails outright, and the redo is then the
whole study.
