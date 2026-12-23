# MDS 3.01 — Probability: Distributions, Expectation and Bayes

Topic 3.01 of **Mathematics for Data Scientists — The Complete
Course** (The Architect's AI Workshop), opening Module 3,
Probability and statistical inference.

A positive result, a flagged transaction, a vendor's accuracy
claim — none of them means anything until the base rate is on
the table. This topic builds the working distributions
(Bernoulli, binomial, Poisson, and the normal stated ahead of
its earning), expectation and variance, and one Bayes update
counted in full, by hand and in code, until the two routes
certify each other.

## Files

- `exercise.md` — the tutorial exercise: three updating
  problems (one of them a base-rate trap), the reference
  answers and the rubric (pass mark 70 of 100, with redo
  routing).
- `starter.py` — the starting code: the Bayes function from
  the coding session with the three problems' inputs left
  blank, and the count-table template. Counts come before
  formulas.
- `reference_solution.py` — the complete reference solution:
  the coding session's distributions and posterior, worked
  both exactly and by simulation, plus the three tutorial
  problems and the extension. Attempt the exercise before
  reading it.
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
named as such. The clinic, the courier, the fraud detector and
the vendor in this topic are fictional teaching examples.
