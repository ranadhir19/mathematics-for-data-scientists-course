# MDS 2.02 — The Chain Rule: Backpropagation's Engine

Module 2, Calculus for optimisation. Topic 2 of Mathematics for Data
Scientists — The Complete Course (free, on The Architect's AI
Workshop).

Companion repository: https://github.com/ranadhir19/mathematics-for-data-scientists-course

## The idea

A neural network is one long composition: each layer's output is the
next layer's input. The chain rule prices such a composition one link
at a time — the rate of the whole is the product of the local rates —
and backpropagation is that rule plus bookkeeping: run the graph
forwards recording every value, then walk backwards multiplying local
rates, and wherever a value feeds two later nodes, sum the
contributions arriving from both. An autodiff engine is nothing more
than that bookkeeping, mechanised: every value remembers how it was
made, and every operation knows only its own local backward rule.

## The four parts

- Part 1, Learning Session: the chain rule stated in words — the rate
  of a composition is the product of its local rates — and
  backpropagation named as that rule plus bookkeeping, with forks
  summed.
- Part 2, Whiteboard: a three-function composition differentiated
  forwards through its values (three, nine, eighteen) and backwards
  through its rates, ending at a gradient of eighteen, confirmed by
  expanding the composition into one polynomial.
- Part 3, Coding Session: a tiny autodiff in pure Python — addition,
  multiplication and squaring, each with its own local backward
  rule — reproducing the board's numbers and passing a
  finite-difference gradient check, then pricing one training-shaped
  graph.
- Part 4, Tutorial: three chains to price by hand and by engine — a
  longer chain with a fork whose dropped contribution is the planted
  error, a new cube operation to add to the autodiff and prove, and a
  two-input branching graph whose two gradients differ for a reason
  the learner must state. The exercise is in `exercise.md`; the
  starter code is `starter.py`; the worked reference is
  `reference_solution.py`.

## Working rule for this topic

Forward values are data, gradients are bookkeeping, and bookkeeping
is checked by a second route or it is not finished.
