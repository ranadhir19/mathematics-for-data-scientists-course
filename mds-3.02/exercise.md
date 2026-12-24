# MDS 3.02 Tutorial Exercise — Three Estimation Problems, One of Which Is a Trap About Who Was Sampled

Three estimation problems, worked the topic's pattern: state
the estimate, price its wobble, build the interval, then say
what the interval permits you to claim and what it forbids. A
correct interval with no claim sentence earns half the
exercise. A confident claim the interval forbids fails it,
however tidy the arithmetic.

## Provided material

- The three problems below, with their givens.
- `starter.py` — the interval and sample-size functions from
  the coding session, with the problem inputs left blank, and
  the six-line board template (estimate, spread, standard
  error, margin, interval, claim sentence — all six lines
  required before an answer is accepted).
- `reference_solution.py` — the complete reference solution.
  Attempt the exercise first; the tutorial video works the
  problems openly but does not narrate the answers.

## The problems

1. **The checkout claim.** A fictional online shop measures
   four hundred completed checkouts and finds twelve percent
   ended in a purchase. The product team wants to announce
   that conversion is at least fifteen percent. Build the
   ninety-five percent interval for the true conversion rate,
   and write the sentence the team may honestly publish
   instead.
2. **The sample size.** A fictional support team will tolerate
   a margin of one point five minutes on average handle time;
   a pilot suggests a standard deviation of six minutes. How
   many calls must they sample before the study starts — and
   why must that number be settled before, not after, the data
   arrives?
3. **The trap candidate.** A fictional polling post surveys
   twenty-five hundred self-selected readers, finds sixty-four
   percent favour a change, and reports a margin under two
   points as proof the wider customer base agrees. Compute the
   interval the arithmetic offers — then explain why the
   narrow interval does not rescue the claim, naming the
   failure the interval was never built to price.

**Extension (optional, ungraded):** for Problem 1, find the
sample size at which an observed rate of exactly twelve
percent would carry a margin of one percentage point, and
state what that size implies about the cost of the team's
original announcement.

## Reference answers

1. Problem 1 — observed rate 0.12 on 400 checkouts. Standard
   error: the square root of 0.12 times 0.88 over 400, which
   is the square root of 0.000264, about 0.01625. Margin: 1.96
   times that, about 0.0318. Interval: about 0.088 to about
   0.152 — roughly nine to fifteen percent. The honest
   sentence: the announcement is forbidden — the interval
   reaches down to about nine percent, so the data are
   consistent with conversion well below fifteen; the team may
   publish the estimate of twelve percent with its interval
   and its sample size, and may claim fifteen only when a
   sample large enough to put the interval's lower end above
   fifteen has actually been collected. Noting that the
   interval's top end barely crosses fifteen is not a rescue:
   a claim of "at least" is a claim about the lower end.
2. Problem 2 — the margin formula inverted. Sample size is
   1.96 times the standard deviation over the tolerated
   margin, all squared: 1.96 times 6 over 1.5 is 7.84, squared
   is about 61.47, so the team must sample 62 calls — always
   rounding a sample size up, never to the nearest, because
   rounding down buys a margin wider than the one tolerated.
   The before-not-after sentence: the size must be fixed
   before collection because choosing when to stop by watching
   the interval as data arrives — stopping the moment it looks
   narrow enough — breaks the coverage promise the interval
   advertises; the procedure audited in the coding session
   sampled a fixed number every repetition, and a
   stop-when-happy rule is a different, dishonest procedure
   wearing the same interval.
3. Problem 3 — the trap: observed 0.64 on 2,500 readers.
   Standard error: the square root of 0.64 times 0.36 over
   2,500, exactly 0.0096. Margin about 0.0188, under two
   points as advertised. Interval: about 0.621 to about 0.659.
   The failure the interval never priced: the standard error
   formula assumes a random sample from the population the
   claim is about, and self-selected readers are not a random
   sample of the customer base — readers who chose to answer
   differ from customers who did not in ways no sample size
   shrinks, because the bias is in who is missing, not in how
   many answered. The interval honestly prices sampling noise
   around the readers' opinion and says nothing about the
   customers'. A correct interval with no naming of the
   selection failure earns the correctness marks only; the
   trap is the exercise.
- Extension — the sample-size form gives 0.1056 multiplied by
  196 squared — about 4,057 checkouts, roughly ten times the
  sample the team actually has.

## Rubric

- Computational correctness — 30 percent. Every standard error
  uses the right denominator — root n for a mean or a rate,
  n minus one inside a sample variance; every sample size
  rounded up.
- Interpretation — 30 percent. Each problem ends in a claim
  sentence the interval actually permits — Problem 1's
  sentence must be about the lower end, Problem 2's must name
  the fixed-before-collection rule.
- Honesty about limits — 20 percent. The answers state that
  each interval prices sampling noise only, under the sampling
  scheme actually used, and that Problem 3's failure is not
  repairable by a larger sample of the same kind.
- Communication — 20 percent. All six template lines shown for
  every problem — an interval with no claim sentence is an
  unfinished answer in this topic.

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
