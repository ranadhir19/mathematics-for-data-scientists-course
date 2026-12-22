# MDS Capstone 2 — Gradient Descent and a Tiny Autodiff

Module 2 taught the calculus; this capstone makes you run it as
a system. Extend the course's tiny autodiff (built in MDS 2.02)
into a small training library, implement gradient descent with
momentum on top of it, train a two-layer network on the provided
problem, and gradient-check every operation. No framework
training calls: the autodiff, the momentum update and the
training loop are yours.

## Provided material

- `starter.py` — the MDS 2.02 autodiff (addition,
  multiplication, squaring) with the rectified-linear operation
  included, the provided problem, and the momentum loop skeleton
  with the velocity update left blank. The starter contains ONE
  deliberate defect, in a place this module has taught you to
  check.
- The provided problem: six fictional input and target pairs
  tracing a parabola — inputs −1, −0.6, −0.2, 0.2, 0.6, 1 with
  targets 1, 0.36, 0.04, 0.04, 0.36, 1 — and a fixed starting
  network of three rectified-linear hidden units (the starting
  weights are in `starter.py`). Training settings: step size
  0.05, momentum 0.9, 300 epochs.
- `writeup_template.md` — the skeleton for the honesty write-up,
  with the question at the top.
- `reference_solution.py` — the complete reference solution.
  Attempt the capstone first; the walkthrough video solves it
  openly.

## Required deliverables

1. The rectified-linear operation repaired, plus gradient-check
   output for **every** operation — addition, multiplication,
   squaring and the rectified linear — each checked at inputs in
   every region where its behaviour changes, against a central
   finite difference.
2. Gradient descent with momentum implemented on the autodiff,
   with the five-step hand trace on the squared-distance loss
   (squared distance from w to 3, start w = 0, step size 0.1,
   momentum 0.5) reproduced in code and matched to the hand
   numbers: positions 0.6, 1.38, 2.094, 2.6322, about 2.9749;
   final loss about 0.0006, against plain descent's position
   about 2.017 and loss about 0.966 after the same five steps.
3. The training run on the provided problem at the stated
   settings, reported as a loss trace (epochs 0, 25, 50, 100,
   200, 300 at minimum) with final predictions beside targets.
4. The honesty write-up (about 200–300 words): when the loss
   stopped improving, optimiser failure or architecture limit —
   with the evidence stated (checked gradients, the trace's
   shape, and what change would actually lower the floor).

## Reference answers

- The rectified-linear check at input −2: the starter's autodiff
  reports 1, a central finite difference reports 0 — that split
  is the defect. Fixed, both report 0; at input 2 both report 1.
  The square check at 3 reports 6 by both routes.
- Momentum trace (step size 0.1, momentum 0.5, squared distance
  from 3, start 0): velocities 0.6, 0.78, 0.714, 0.5382, about
  0.3427; positions 0.6, 1.38, 2.094, 2.6322, 2.9749; final loss
  about 0.0006, against plain descent's position about 2.017 and
  loss about 0.966 after the same five steps.
- Training (step size 0.05, momentum 0.9, 300 epochs): loss
  about 0.085733 at epoch 0, 0.008122 at 25, 0.006184 at 50,
  0.005690 at 100 and 0.005689 at 200 and 300; final predictions
  about 0.9467, 0.4667, −0.0133, −0.0133, 0.4667, 0.9467.

## Rubric

- Computational correctness — 30 percent. Every operation's
  gradient check passes in every region (an unnoticed starter
  gradient of 1 at a negative input, reported as a passing
  check, fails this criterion outright); the momentum trace
  matches the hand numbers; the training trace reproduces from
  the stated start and settings.
- Interpretation — 30 percent. The momentum trace is read
  correctly — velocity as accumulated direction, not a bigger
  step size — and the predictions are read against the targets,
  including the negative predictions at the middle inputs named
  as the approximation's shape.
- Honesty about limits — 20 percent. The write-up names the
  piecewise-linear floor with evidence and states what would
  lower it — more pieces — and what would not — more epochs.
- Communication — 20 percent. The submission can be audited end
  to end: checks, trace and write-up agree with each other.

**Pass mark and redo routing:** the four criteria above are
scored in points — correctness 30, interpretation 30, honesty
20, communication 20 — for a total of 100. The pass mark is 70
of 100, with no criterion below half its points. A submission
below the pass mark redoes only the sections whose criteria
fell short: a correctness shortfall redoes the failed task's
computation by hand and in code; an interpretation shortfall
redoes the read-back of the affected task; an honesty shortfall
adds the missing limit statement; a communication shortfall
rewrites the affected answer in words before symbols. The
honesty fail rule stands above the points: a hand–code
disagreement left unnoticed fails the exercise outright, and
the redo is then the whole exercise.
