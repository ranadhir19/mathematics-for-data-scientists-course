# MDS 3.02 — Estimation and Uncertainty: How Much Data Does a Claim Need?

Topic 3.02 of **Mathematics for Data Scientists — The Complete
Course** (The Architect's AI Workshop), the second topic of
Module 3, Probability and statistical inference.

Every dashboard number is an estimate wearing a costume of
certainty. This topic prices the wobble underneath it: the
standard error, the confidence interval built by hand from a
small sample, a coverage audit that finds the textbook
multiplier slightly broken and repairs it, the bootstrap, and
the sample-size question answered before the data arrives.

## Files

- `exercise.md` — the tutorial exercise: three estimation
  problems (one of them a trap about who was sampled, not how
  many), the reference answers and the rubric (pass mark 70
  of 100, with redo routing).
- `starter.py` — the starting code: the interval and
  sample-size functions from the coding session with the three
  problems' inputs left blank, and the six-line board template.
  All six lines are required before an answer is accepted.
- `reference_solution.py` — the complete reference solution:
  the coding session's simulation and bootstrap, worked
  exactly and by simulation, plus the three tutorial problems
  and the extension. Attempt the exercise before reading it.
- `validate.py` — the folder's own checks: file completeness,
  compilation, and the reference solution reproducing every
  published answer.

## Run it

```bash
python3 validate.py
python3 reference_solution.py
```

All datasets and scenarios in this course are openly licensed,
public, or fictional composites created for teaching, and are
named as such. The cafe, the filling machine, the online shop,
the support team and the reader poll in this topic are
fictional teaching examples.
