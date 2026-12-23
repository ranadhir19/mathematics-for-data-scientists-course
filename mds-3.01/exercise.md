# MDS 3.01 Tutorial Exercise — Three Updating Problems, One of Which Is a Base-Rate Trap

Three updating problems, worked the board's way: counts first,
formula second, and a sentence naming what the posterior means
for the decision at hand. One of the three is a base-rate trap
wearing a vendor's accuracy claim. Finding it is worth as much
as solving it.

## Provided material

- The three problems below, with their givens.
- `starter.py` — the exact Bayes function from the coding
  session, with the problem inputs left blank, and the
  count-table template. A per-ten-thousand or
  per-hundred-thousand count table is required before any
  formula answer is accepted.
- `reference_solution.py` — the complete reference solution.
  Attempt the exercise first; the tutorial video works the
  problems openly but does not narrate the answers.

## The problems

1. **The fraud detector.** A fictional fraud detector watches
   transactions of which two in a thousand are fraudulent. The
   detector catches ninety-nine percent of fraud and falsely
   flags one percent of honest traffic. A transaction is
   flagged: what is the chance it is truly fraud, and what
   does that mean for the review queue?
2. **The sequential update.** A fictional quality signal starts
   at a prior of twenty percent. A test with sensitivity
   eighty percent and a false-positive rate of ten percent
   comes back positive — update. The same test, run again
   independently, comes back negative — update again, from
   your new prior, and say in one sentence why the answer is
   not back where it started.
3. **The trap candidate.** A vendor offers a fictional
   screening test described as ninety-nine percent accurate,
   with sensitivity and specificity both ninety-nine percent,
   for a condition affecting one person in a thousand. Compute
   what a positive means here, then write the one sentence you
   would send back to the vendor.

**Extension (optional, ungraded):** for Problem 1, find the
false-positive rate at which a flag would mean fraud with
probability exactly one half, holding prevalence and
sensitivity fixed, and state in one sentence what that rate
demands of the detector.

## Reference answers

1. Problem 1 — prevalence 0.002, sensitivity 0.99,
   false-positive rate 0.01. Per hundred thousand transactions:
   200 are fraud, 198 caught; 99,800 are honest, 998 falsely
   flagged. Posterior: 198 over 198 plus 998, which is 198 over
   1,196, about 16.6 percent. The decision sentence: roughly
   five of every six flagged transactions are honest, so the
   queue must be staffed and priced as a mostly-honest review
   workload — the detector is a triage tool, not a verdict, and
   a team that treats a flag as proof will punish its best
   customers at scale.
2. Problem 2 — prior 0.20. After the positive (sensitivity
   0.80, false-positive rate 0.10): 0.20 times 0.80 over 0.20
   times 0.80 plus 0.80 times 0.10, which is 0.16 over 0.24 —
   exactly two thirds, about 66.7 percent. After the
   independent negative (a negative arrives with probability
   0.20 from a true case and 0.90 from a non-case): two thirds
   times 0.20 over two thirds times 0.20 plus one third times
   0.90, which is about 0.1333 over about 0.4333 — four
   thirteenths, about 30.8 percent. The reconciliation
   sentence: the answer is not back at twenty percent because
   the two results are not equally strong — a positive from
   this test multiplies the odds by eight, a negative only
   divides them by four point five, so the pair nets out above
   the prior. An answer that averages the two results, or
   restarts from the original prior for the second update,
   fails the interpretation mark even if its arithmetic is
   clean.
3. Problem 3 — the trap: prevalence 0.001, sensitivity 0.99,
   false-positive rate 0.01. Per hundred thousand people: 100
   have the condition, 99 caught; 99,900 do not, 999 falsely
   flagged. Posterior: 99 over 99 plus 999, which is 99 over
   1,098, about 9.0 percent. The vendor sentence: ninety-nine
   percent sensitivity and specificity describe the test given
   the condition, not the condition given the test — at this
   prevalence about ten of every eleven positives are false
   alarms, and any deployment priced on the ninety-nine percent
   figure is priced on the wrong conditional. Naming which
   conditional the vendor quoted, with the count table as
   evidence, is the whole task; a correct posterior with no
   vendor sentence earns the correctness marks only.
- Extension — the false-positive rate must fall to about 0.198
  percent — 198 over 99,800 — roughly a fivefold tightening.

## Rubric

- Computational correctness — 30 percent. Every count table
  balances; every posterior agrees with the exact formula
  route in code.
- Interpretation — 30 percent. Each problem ends in a decision
  sentence that uses the posterior, not the sensitivity —
  Problem 2's sentence must name the asymmetric strength of
  the two results.
- Honesty about limits — 20 percent. The answers state that
  each posterior holds only at the stated prevalence and
  under the stated independence in Problem 2, and that a
  changed base rate changes every answer.
- Communication — 20 percent. Counts shown before formulas
  for every problem — a formula-only answer is an unfinished
  answer in this topic.

A hand–code disagreement left unnoticed fails the exercise on
correctness regardless of other marks.

**Pass mark and redo routing:** the four criteria above are
scored in points — correctness 30, interpretation 30, honesty
20, communication 20 — for a total of 100. The pass mark is 70
of 100, with no criterion below half its points. A submission
below the pass mark redoes only the sections whose criteria
fell short: a correctness shortfall redoes the failed
problem's computation by hand and in code; an interpretation
shortfall redoes the read-back of the affected problem; an
honesty shortfall adds the missing limit statement; a
communication shortfall rewrites the affected answer in words
before symbols. The honesty fail rule stands above the points:
a hand–code disagreement left unnoticed fails the exercise
outright, and the redo is then the whole exercise.
