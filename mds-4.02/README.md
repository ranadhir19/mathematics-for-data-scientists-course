# MDS 4.02 — Constraints and Regularisation

Topic 4.02 of **Mathematics for Data Scientists — The Complete
Course** (The Architect's AI Workshop), the second topic of
Module 4, Optimisation and information.

Every real optimisation problem is constrained. A Lagrange
multiplier prices a constraint locally in the objective's own
units; ridge and lasso regularisation are the penalty twins of
$L_2$ and $L_1$ budget constraints. On an orthonormal design,
ridge shrinks every coefficient proportionally while lasso's
diamond geometry zeroes weak features exactly.

## Files

- `exercise.md` — the tutorial exercise: three recorded
  problems (ridge penalty, lasso penalty, spend-cap constraint),
  the three-line translation template (constraint/penalty twin,
  computed budget, multiplier meaning with direction), the
  reference answers, the optional budget-tightening extension,
  and the rubric (pass mark 70 of 100, with redo routing).
- `starter.py` — the starting code: the Part 3 orthonormal
  design, ridge and lasso paths, and $L_1$ corner geometry with
  the tutorial translation functions left blank, plus the
  three-line translation template.
- `reference_solution.py` — the complete reference solution:
  the whiteboard equality and cap-contrast checks, the Part 3
  code as published (keeping the unaveraged-RSS convention),
  and the computed budgets and multiplier checks for Problems
  1–3 and the extension. Attempt the exercise before reading it.
- `validate.py` — the folder's own checks: file completeness,
  compilation, and the reference solution reproducing every
  published exact answer.

## Run it

```bash
python3 validate.py
python3 reference_solution.py
```

All datasets and scenarios in this course are openly licensed,
public, or fictional composites created for teaching, and are
named as such. The orthonormal design, the exposure split, and
the three recorded tutorial problems in this topic are fictional
teaching examples.
