# Capstone 4 — Optimise Something Real

Capstone 4 of **Mathematics for Data Scientists — The Complete
Course** (The Architect's AI Workshop), closing Module 4,
Optimisation and information, and the whole course.

Train a provided logistic model on eight fictional scooter trips
under a hard size budget: implement and compare two optimisers,
handle the constraint explicitly, and report the
information-theoretic reading of the final model's loss.

## Files

- `exercise.md` — the full brief: the provided problem, the five
  deliverables, reference answers and the rubric (pass mark 70
  of 100, with redo routing; an infeasible final model fails
  outright, above the points).
- `starter.py` — the starting code: the problem, and a constraint
  helper with a planted defect — it clips to a square instead of
  projecting onto the circle. Finding it is the first graded act.
- `reference_solution.py` — the complete reference solution
  (projected gradient descent, projected Adam, the corrected
  projection, the information reading in NumPy). Attempt the
  capstone before reading it.
- `writeup_template.md` — the skeleton report file, with the
  five required sections in order.
- `validate.py` — the folder's own checks: file completeness,
  compilation, the starter defect present as designed, and the
  reference solution reproducing the published numbers.

## Run it

```bash
python3 validate.py
python3 reference_solution.py
```

All datasets and scenarios in this course are openly licensed,
public, or fictional composites created for teaching, and are
named as such. The rental scooter fleet, its eight trips and its
inspection outcomes in this capstone are a fictional composite
invented for teaching.
