# MDS 4.01 — Convexity and Gradient Methods

Topic 4.01 of **Mathematics for Data Scientists — The Complete
Course** (The Architect's AI Workshop), the first topic of
Module 4, Optimisation and information.

Convexity decides whether a local minimum is the global minimum;
curvature decides how fast gradient methods can walk to it.
This folder rebuilds the whiteboard bowl and its greedy
overshoot, compares gradient descent, momentum and Adam on one
ill-conditioned bowl from the same start, and supplies three
recorded descent traces for the tutorial diagnosis exercise.

## Files

- `exercise.md` — the tutorial exercise: three recorded traces
  (Trace A, Trace B, Trace C), the three-line diagnosis template
  (pathology, computed proof, remedy with priced setting), the
  reference answers, the optional rescaling extension, and the
  rubric (pass mark 70 of 100, with redo routing).
- `trace_a.csv`, `trace_b.csv`, `trace_c.csv` — the three
  recorded descent traces as data files.
- `starter.py` — the starting code: the Part 3 whiteboard and
  ill-conditioned bowl comparisons, with the trace-diagnosis
  functions left blank, plus the three-line diagnosis template.
- `reference_solution.py` — the complete reference solution:
  Part 3 code as published, plus the computed proofs, priced
  remedies, and optional rescaled Trace B extension. Attempt the
  exercise before reading it.
- `validate.py` — the folder's own checks: file completeness,
  compilation, trace CSV integrity, and the reference solution
  reproducing every published exact answer.

## Run it

```bash
python3 validate.py
python3 reference_solution.py
```

All datasets and scenarios in this course are openly licensed,
public, or fictional composites created for teaching, and are
named as such. The bowls and descent traces in this topic are
fictional teaching examples.
