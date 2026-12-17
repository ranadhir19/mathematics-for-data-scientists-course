# MDS 1.03 Tutorial Exercise — Choose the Number of Components, and Defend It Twice

From MDS 1.03 Part 4 (Tutorial). Work the tasks before reading the reference answers.

## Provided material

A fictional dataset is summarised by the variance each of its four components carries: 9, 4, 1, and 0.25, in order. The cumulative-variance rule is stated in advance: keep enough components to reach ninety percent of the total variance.

- **Task 1:** Turn the four variances into shares of the total and a running total, by hand, then in code.
- **Task 2:** Choose a number of components using the stated ninety-percent rule, and write down the choice the rule forces.
- **Task 3:** Choose again, a second way, from the shape of the shares themselves — where does the gain from one more component stop being worth its price? If the two ways agree, say why that agreement is reassuring. If they disagreed, say which you would trust and what extra evidence would settle it.

## Reference answers

1. **Shares and running totals:** the total variance is 14.25. The shares are, in order, about 63.16 percent, 28.07 percent, 7.02 percent and 1.75 percent. The running totals are about 63.16 percent after one component, 91.23 percent after two, 98.25 percent after three, and 100 percent after four.
2. **The rule's choice: two components.** One component reaches only about 63.16 percent, below the stated ninety-percent rule; two reach about 91.23 percent, the first count that satisfies it. The rule was stated before the numbers were read, so the choice is the rule's, not a preference dressed as one.
3. **The structural choice: also two components.** The marginal gains collapse after the second component — the third adds only about 7.02 percent and the fourth only about 1.75 percent, against 28.07 percent for the second. The elbow sits after component two, and every component past it costs a full stored dimension for a single-digit share. Two independent defences, one answer: keep two, drop two, and record the priced loss — about 8.77 percent of the variance — with the decision.

**Extension (optional, ungraded):** state one circumstance in which you would overrule both defences and keep three components anyway — for example, if the third component, small in variance, carried the one signal the downstream task exists to detect — and name the extra evidence you would demand before paying for it. Variance is a price, not a verdict on importance.

## Rubric

Scored in points, total 100:

- Computational correctness — 30 points (shares and running totals agree between hand and code).
- Interpretation — 30 points (each defence names its criterion — the pre-stated cumulative rule, and the marginal-gain shape — not merely the number chosen).
- Honesty about limits — 20 points (the learner states the priced loss of the chosen count, and one thing variance share cannot measure, such as a small component carrying a rare but decisive signal).
- Communication — 20 points (the decision and both defences stated in words a practitioner could audit).

**Pass mark and redo routing:** the pass mark is 70 of 100, with no criterion below half its points. A submission below the pass mark redoes only the sections whose criteria fell short: a correctness shortfall redoes the failed task's computation by hand and in code; an interpretation shortfall redoes the read-back of the affected task; an honesty shortfall adds the missing limit statement; a communication shortfall rewrites the affected answer in words before symbols. The honesty fail rule stands above the points: a hand–code disagreement left unnoticed fails the exercise outright, and the redo is then the whole exercise.
