# Capstone 2 — Gradient Descent and a Tiny Autodiff

Capstone 2 of **Mathematics for Data Scientists — The Complete
Course** (The Architect's AI Workshop), closing Module 2,
Calculus for optimisation.

Grow the tiny autodiff from MDS 2.02 into a small training
library: gradient-check every operation in every region,
implement gradient descent with momentum, and train a two-layer
network on a provided problem — six fictional pairs tracing a
parabola — then judge honestly why the loss stops where it
stops.

## Files

- `exercise.md` — the full brief: provided material, the four
  deliverables, reference answers and the rubric (pass mark 70
  of 100, with redo routing).
- `starter.py` — the starting code: the MDS 2.02 autodiff with
  the rectified-linear operation, the provided problem, and the
  momentum loop skeleton. It contains one deliberate defect;
  your gradient checks are the detector.
- `reference_solution.py` — the complete reference solution
  (extended autodiff with the repaired rectified-linear
  backward rule, gradient checks, momentum training loop).
  Attempt the capstone before reading it.
- `writeup_template.md` — the skeleton for the honesty
  write-up.
- `validate.py` — the folder's own checks: file completeness,
  compilation, the starter defect present as designed, and the
  reference solution reproducing the published trace and
  predictions.

## Run it

```bash
python3 validate.py
python3 reference_solution.py
```

All datasets and scenarios in this course are openly licensed,
public, or fictional composites created for teaching, and are
named as such. The six training pairs in this capstone are a
fictional teaching example tracing a parabola.
