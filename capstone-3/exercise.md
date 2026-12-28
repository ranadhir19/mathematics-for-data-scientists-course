# MDS Capstone 3 — An Honest Statistical Study

Module 3 taught the machinery of honest inference; this capstone
makes you run it as one study, end to end. A provided dataset
and a live question: produce estimates with intervals, one
pre-registered hypothesis test, and a regression read as
inference, with a limitations section that names what the data
cannot decide. It is graded on calibration of the claims to the
evidence.

## The study

A fictional tool-lending library — one branch, one month — lent
ladders, drills and projectors on forty loans. Half the
borrowers, assigned by a coin flip recorded in the data,
received a reminder message the day before the return was due;
half did not. The live question is the branch manager's: did
the reminders bring the tools back sooner? The outcome is
minutes late, negative when a tool returned early.

## The study registration (fixed before the outcome column is released)

- Null: equal group means for minutes late.
- Statistic: pooled two-sample t.
- Level: two-sided 0.05.
- Sample size: fixed at 20 loans per group.
- Primary outcome: minutes late. Secondary summary: the
  on-time rate.

A test designed after its answer is a story, not a procedure:
the registered test is the test that was registered, not one
chosen after the outcome was seen.

## Provided material

- `starter.py` — the data export exactly as handed over (44
  rows), the registration, and skeletons for the cleaning,
  estimates, registered test and regression. The export
  contains a defect this module has taught you to hunt for,
  unannounced beyond the standing instruction to show the
  cleaning.
- `writeup_template.md` — the skeleton report file, with the
  five required sections in order (cleaning, estimates,
  registered test, regression, limitations).
- `reference_solution.py` — the complete reference solution.
  Attempt the capstone first; the walkthrough video solves it
  openly.

## Required deliverables

1. The cleaned dataset (one row per loan) with the cleaning
   shown: how the defect was found, which rows it touched, and
   the sample size it leaves.
2. The estimates with their intervals: both group means, the
   difference in means with its 95 percent interval, and the
   on-time rates with the gap's interval.
3. The registered test exactly as registered — null, statistic,
   level, degrees of freedom, p-value, verdict — with the
   p-value stated in words correctly (a probability about the
   data under the null).
4. The regression of minutes late on the reminder indicator and
   distance, every coefficient reported with its standard error
   and interval and read in words — including the distance
   coefficient's honest reading.
5. The limitations section (about 200–300 words): what this
   study cannot decide — scope (one branch, one month, this
   catalogue of tools), precision (what a follow-up would need),
   and reach (habit versus one month's returns) — each limit
   tied to the design fact that creates it.

## Reference answers

- Cleaning leaves 40 loans (20 per group). The export carries
  44 rows: four loans (R-07, R-13, C-04, C-18) were exported
  twice, word for word. The naive 44-row analysis reports group
  means about minus 2.09 and 9.0 and a difference of about
  minus 11.09 minutes — wrong dataset, wrong standard errors.
- On the cleaned data: reminder mean exactly minus 2.1 minutes
  (sum minus 42), control mean exactly 9.4 (sum 188); pooled
  standard deviation about 6.276; standard error of the
  difference about 1.985; difference exactly minus 11.5 with
  interval about minus 15.52 to minus 7.48.
- On-time rates 0.75 (15 of 20) against 0.15 (3 of 20); gap
  0.60 with Wald interval about 0.354 to 0.846.
- Registered test: t about minus 5.79 at 38 degrees of freedom,
  p about 1.09e-6 (near one in a million); verdict reject the
  null at the registered level.
- Regression: intercept about 10.485 (standard error about
  2.497); reminder coefficient about minus 11.517 (standard
  error about 2.004, interval about minus 15.58 to minus 7.46);
  distance coefficient about minus 0.430 (standard error about
  0.814, p about 0.60, interval about minus 2.08 to plus 1.22 —
  covering zero); group distance means about 2.485 and 2.525
  kilometres.
- Follow-up sizing: about 25 loans per group to detect a
  five-minute difference at 80 percent power with the observed
  pooled spread (normal approximation, stated as such).

## Rubric

- Computational correctness — 30 percent. The cleaned sample
  size is 40 — a report built on 44 rows fails this criterion
  outright; hand and code agree on every estimate; the
  registered test is the test that was registered, not one
  chosen after the outcome was seen.
- Interpretation — 30 percent. Every interval is read in its
  units and direction; the p-value is never stated as a
  probability about the null; the distance coefficient is read
  as undecided, not as zero.
- Honesty about limits — 20 percent. The limitations section
  names the scope, precision and reach limits with their design
  causes, and claims nothing the design cannot carry — no second
  branch, no second season, no habit claim.
- Communication — 20 percent. The report can be audited end to
  end: cleaning, estimates, test, regression and limitations
  agree with each other and with the numbers in the data file.

**Pass mark and redo routing:** the four criteria above are
scored in points — correctness 30, interpretation 30, honesty
20, communication 20 — for a total of 100. The pass mark is 70
of 100, with no criterion below half its points. A submission
below the pass mark redoes only the sections whose criteria
fell short: a correctness shortfall redoes the affected
section's computation by hand and in code; an interpretation
shortfall redoes the read-back of the affected estimate; an
honesty shortfall adds the missing limitation; a communication
shortfall rewrites the affected section so the report can again
be audited end to end. The trap rule stands above the points: a
report built on 44 rows fails outright, and the redo is then
the whole study.
