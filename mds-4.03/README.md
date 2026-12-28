# MDS 4.03 — Information Theory Basics: Entropy, Cross-Entropy and KL

Topic 4.03 of **Mathematics for Data Scientists — The Complete
Course** (The Architect's AI Workshop), the third and final
topic of Module 4, Optimisation and information.

Classification losses are information prices in disguise.
Entropy is the floor of expected surprise for a distribution;
cross-entropy is the cost of coding the world with a model;
and KL divergence is the extra surprise paid for the mismatch
— asymmetric, non-negative, and measured in bits (base 2) or
nats (natural log). Every quantity in this folder carries its
unit explicitly.

## Files

- `exercise.md` — the tutorial exercise: one true distribution
  over three outcomes and two candidate models (Model A and
  Model B), the four-line pricing template (term-by-term
  divergence, difference in nats per observation, difference
  scaled to 1,000 observations, matters-or-not verdict with
  reason), reference answers, optional perplexity extension,
  and the rubric (pass mark 70 of 100, with redo routing).
- `starter.py` — the starting code: the Part 3 information
  quantities, whiteboard source, disagreement, mutual
  information, and classifier charges with `kl(...)` left
  blank, plus the three tutorial distributions and four-line
  pricing template.
- `reference_solution.py` — the complete reference solution:
  Part 3 code as published, plus term-by-term tutorial
  divergences in nats and bits, 1,000-observation scaling,
  largest-error identification, and the perplexity extension.
  Attempt the exercise before reading it.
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
named as such. The monitoring-widget source, the classifier
stages, and the three-outcome candidate models in this topic
are fictional teaching examples.
