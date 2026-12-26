# MDS 3.03 — Testing and Regression as Inference

Topic 3.03 of **Mathematics for Data Scientists — The Complete
Course** (The Architect's AI Workshop), the third and final
topic of Module 3, Probability and statistics: reasoning under
uncertainty.

MDS 3.02 taught every estimate to travel with its margin; this
topic turns that margin into a decision procedure. A hypothesis
test prices how surprising the data would be if the boring
claim — no effect, slope zero — were true; that price, the
p-value, is a probability about the data, never about the
hypothesis. A regression read as inference is the same
machinery in different clothes, and a family of twenty honest
tests manufactures a false winner in about sixty-four percent
of families unless a stated correction, bought with power,
repairs it.

## Files

- `exercise.md` — the tutorial exercise: a fictional analysis
  memo about a fictional music app, written to contain exactly
  six overclaims, with the review template, the reference
  answers and the rubric (pass mark 70 of 100, with redo
  routing).
- `starter.py` — the starting code: the coding session's
  regression-as-inference and multiple-comparisons code with
  the memo's inputs left blank, and the four-line review
  template (claim, rule broken, priced correction, honest
  replacement sentence — all four lines required per claim).
- `reference_solution.py` — the complete reference solution:
  the coding session's code as published, plus the tutorial's
  priced corrections. Attempt the exercise before reading it.
- `validate.py` — the folder's own checks: file completeness,
  compilation, and the reference solution reproducing every
  published exact answer (simulation outputs are checked only
  for landing near their exact values, as the lesson teaches).

## Run it

```bash
python3 validate.py
python3 reference_solution.py
```

All datasets and scenarios in this course are openly licensed,
public, or fictional composites created for teaching, and are
named as such. The recipe app, the five trainees, the
simulated quarters and the music app memo in this topic are
fictional teaching examples.
