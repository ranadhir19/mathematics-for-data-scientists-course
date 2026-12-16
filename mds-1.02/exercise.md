# MDS 1.02 Tutorial — Diagnose the Misfit

From Part 4 of MDS 1.02. A fit that misses is telling you something;
the residuals say what. Work all three tasks before reading the
reference answers.

Starter code: `starter.py` (the arrays are built; the fits for Tasks
1 and 3 are yours to write). Reference solution:
`reference_solution.py`.

## Provided material

All three tasks use inputs zero to three. For Task 2, the fitted
line is provided so the task is diagnosis, not arithmetic:
intercept zero, slope three; predictions 0, 3, 6, 9; residuals
1, −1, −1, 1.

## The three tasks

1. **Fit it.** Four fictional measurements: responses two, two,
   four, eight. Fit the line by the normal equations, list the
   residuals, and run both orthogonality checks.
2. **Read the pattern.** A second fictional dataset: responses one,
   two, five, ten, with the provided fit above. Read the residual
   pattern and say what is at fault.
3. **Test the suspect.** A third dataset: responses two, four, six,
   twenty. One point looks wrong. Test that suspicion properly —
   refit without the suspect point and price its disagreement —
   then say what is at fault here, and how it differs from Task 2.

## Reference answers (verified in NumPy)

1. Task 1 fit: intercept 1, slope 2. Predictions 1, 3, 5, 7;
   residuals 1, −1, −1, 1. Both orthogonality checks pass: the
   residuals sum to zero, and the input-weighted sum — zero times
   one, plus one times minus one, plus two times minus one, plus
   three times one — is zero. The arithmetic is certified before
   any interpretation begins.
2. Task 2 diagnosis — the model class is at fault. The residuals
   1, −1, −1, 1 bow: positive at both ends, negative in the middle,
   the fingerprint of curvature a straight line cannot follow. The
   responses 1, 2, 5, 10 are exactly one plus the square of the
   input, so a quadratic model fits with zero residuals. No data
   point is wrong; the line is the wrong shape. Remedy: enlarge the
   model class, not the dataset.
3. Task 3 diagnosis — the data point is at fault. Refitting on the
   first three points alone gives intercept 2 and slope 2 exactly,
   with zero residuals. That line predicts 8 at input three; the
   recorded response is 20, a disagreement of 12 — one violent,
   isolated disagreement against three points in perfect agreement.
   Remedy: investigate the point (a recording or sensor fault is
   the working hypothesis), and never silently delete it — the
   investigation and the decision are recorded with the analysis.

**Extension (optional, ungraded):** fit Task 3's four points with
the library solver and compare its line with the clean three-point
line. The full fit gives intercept −0.4 and slope 5.6: the single
bad point dragged the slope from 2 to 5.6. Connect that to Part 1's
warning about squaring: large gaps are punished most, so the fit
bends toward the outlier to shrink its gap.

## Rubric (planning document §6)

- Computational correctness, 30 points: the Task 1 fit and both
  checks agree between hand and code.
- Interpretation, 30 points: each diagnosis names the right
  defendant — model class in Task 2, the point in Task 3 — from
  the residual evidence.
- Honesty about limits, 20 points: state one thing residuals
  cannot decide — for example, Task 2's pattern also fits other
  curves, so the quadratic is a diagnosis supported by the exact
  fit, not the only conceivable one.
- Communication, 20 points: each verdict stated with its
  convicting numbers, not as an impression.

**Pass mark and redo routing:** the pass mark is 70 of 100, with no
criterion below half its points. A submission below the pass mark
redoes only the sections whose criteria fell short: a correctness
shortfall redoes the failed task's computation by hand and in code;
an interpretation shortfall redoes the read-back of the affected
task; an honesty shortfall adds the missing limit statement; a
communication shortfall rewrites the affected answer in words
before symbols. The honesty fail rule stands above the points: a
hand–code disagreement left unnoticed fails the exercise outright,
and the redo is then the whole exercise.
