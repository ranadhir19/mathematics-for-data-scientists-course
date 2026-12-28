# Capstone 3 — An Honest Statistical Study

Capstone 3 of **Mathematics for Data Scientists — The Complete
Course** (The Architect's AI Workshop), closing Module 3,
Probability and statistics: reasoning under uncertainty.

Run one honest statistical study end to end on a provided
dataset: a fictional tool-lending library, forty loans, and the
manager's live question — did reminder messages bring the tools
back sooner? Produce estimates with intervals, one hypothesis
test registered before the answer is seen, a regression read as
inference, and a limitations section that names what the data
cannot decide.

## Files

- `exercise.md` — the full brief: the study registration,
  provided material, the five deliverables, reference answers
  and the rubric (pass mark 70 of 100, with redo routing).
- `starter.py` — the starting code: the 44-row data export
  exactly as handed over, the registration, and skeletons for
  the cleaning, estimates, registered test and regression. The
  export contains a defect; finding it is the first graded act.
- `reference_solution.py` — the complete reference solution
  (cleaning, estimates, registered test, regression in
  NumPy/SciPy). Attempt the capstone before reading it.
- `writeup_template.md` — the skeleton report file, with the
  five required sections in order.
- `validate.py` — the folder's own checks: file completeness,
  compilation, the starter defect present as designed (44 rows
  carrying the four duplicated loans), and the reference
  solution reproducing the published estimates, test and
  regression.

## Run it

```bash
python3 validate.py
python3 reference_solution.py
```

All datasets and scenarios in this course are openly licensed,
public, or fictional composites created for teaching, and are
named as such. The tool-lending library, its borrowers and its
forty loans in this capstone are a fictional composite invented
for teaching.
