# MDS 3.03 Tutorial Exercise — Review an Analysis Memo and Find Every Statistical Overclaim

This time the exercise is a document, not a dataset. The
fictional analysis memo below, about a fictional music app's
spring experiments, reaches six confident conclusions. Every
one of them outruns its arithmetic. Your job is to find each
overclaim, name the rule it breaks, and write the sentence the
memo could honestly have printed instead. A spotted overclaim
with no honest replacement sentence earns half its marks.

## The memo (fictional, reproduced in full)

> **Spring experiments — headline findings.**
>
> 1. The test returned a p-value of zero point zero four, so
>    there is a ninety-six percent chance the new home screen
>    works.
> 2. Of the features we examined this spring, the winning one
>    tested significant at the five percent level and we
>    recommend shipping it. (The memo nowhere states that
>    twenty features were examined.)
> 3. The second feature's test was not significant, proving it
>    has no effect. (Its effect estimate is one point two
>    minutes of listening, with a ninety-five percent interval
>    from minus zero point eight to plus three point two.)
> 4. Regression shows premium subscribers listen forty minutes
>    more per week, so upgrading a user will add forty minutes.
> 5. We monitored the headline test weekly and stopped
>    collection in the first week the p-value fell below five
>    percent.
> 6. The third feature's effect is statistically significant,
>    an increase of zero point two percentage points in
>    conversion, and should headline the release notes.

## Provided material

- The memo above, with its six claims numbered.
- `starter.py` — the review template (claim, rule broken,
  priced correction where one exists, honest replacement
  sentence — all four lines required per claim), and the
  Part 3 code with the memo's inputs left blank.
- `reference_solution.py` — the complete reference solution.
  Attempt the exercise first; the tutorial video works the
  review openly but does not narrate the answers.

## Reference answers

1. **The misread p-value.** A p-value of 0.04 prices how
   surprising the data would be if the null were true; it is
   not, and cannot be rearranged into, a 96 percent
   probability that the effect is real — that reading confuses
   the probability of the data given the hypothesis with the
   probability of the hypothesis given the data, the same swap
   MDS 3.01's Bayes beat warned against. Honest sentence:
   "under the null of no effect, data at least this extreme
   would arise about four times in a hundred repetitions; we
   treat this as evidence against the null at the pre-stated
   five percent level, nothing more."
2. **The unreported siblings.** Twenty tests at the five
   percent level carry a family-wise false-positive chance of
   one minus zero point nine five to the twentieth power,
   about sixty-four percent, with about one false winner
   expected per family of twenty innocent tests (Part 3's
   simulation: about sixty-four point eight percent of
   quarters, about one point zero one false winners on
   average). At the Bonferroni per-test level of zero point
   zero zero two five (five percent divided by twenty), a lone
   p-value of zero point zero four does not clear the
   corrected bar. Honest sentence: "one of twenty features
   tested significant at the uncorrected level; under a
   correction for twenty tests it does not, and we report it
   as a lead for a pre-registered follow-up, not a finding."
3. **The proof of nothing.** Non-significance means the data
   did not exclude the null at the stated level — with an
   interval from minus zero point eight to plus three point
   two minutes, the data are equally consistent with a
   three-minute gain, an effect most teams would call
   material. Absence of evidence priced by a wide interval is
   not evidence of absence; the study was too small to decide,
   which is an MDS 3.02 sample-size verdict, not a finding
   about the feature. Honest sentence: "the estimate is one
   point two minutes with an interval from minus zero point
   eight to plus three point two; the study cannot distinguish
   a small loss from a useful gain, and a larger pre-sized
   study is required before any claim either way."
4. **The causal coefficient.** Premium subscribers chose to
   subscribe; the forty-minute gap compares people who differ
   in enthusiasm, free time and habit, not only in
   subscription status, so the coefficient prices association
   under self-selection, not the effect of upgrading anyone.
   No interval or significance level repairs a design flaw.
   Honest sentence: "premium subscribers listen about forty
   minutes more per week than free users in our data; because
   subscribers self-select, this gap does not estimate what
   upgrading would cause, and only a randomised upgrade offer
   could price that."
5. **The stopped collection.** A p-value's advertised rate
   holds for a procedure that samples a fixed amount and tests
   once — MDS 3.02's coverage lesson in testing clothes.
   Checking weekly and stopping at the first dip below the
   line is a family of tests wearing one test's clothing, and
   its true false-positive rate is above the advertised five
   percent by an amount that grows with the number of peeks.
   Honest sentence: "collection was stopped early on a
   favourable interim reading, so the reported p-value
   understates the procedure's error rate; the result is
   exploratory until replicated at a pre-fixed sample size."
6. **Significance sold as importance.** Zero point two
   percentage points may be real and still be worth less than
   the cost of shipping, maintaining and explaining the
   feature; significance prices surprise under the null, never
   value. The memo must state the effect in the units the
   business spends — listeners, minutes, revenue — against a
   pre-stated smallest effect worth acting on. Honest
   sentence: "the effect is estimated at zero point two
   percentage points, statistically distinguishable from zero
   at our sample size and below the one-point threshold we set
   for release-note claims; we record it and do not headline
   it."

**Extension (optional, ungraded):** rewrite the memo's headline
paragraph using only sentences the reference review permits, at
most five sentences, every number carrying its interval or its
test family. (Reference property, not a fixed text: the
paragraph must contain the twenty-test family, the corrected
level, and no causal verb attached to the premium coefficient.)

## Rubric

- Computational correctness — 30 percent. The family-wise price
  is computed, not gestured at — one minus zero point nine
  five to the twentieth; the corrected level is five percent
  over twenty; the wide interval is quoted in the verdict on
  claim 3.
- Interpretation — 30 percent. Each claim ends in an honest
  replacement sentence the arithmetic permits — a verdict of
  "wrong" with no replacement earns half.
- Honesty about limits — 20 percent. The answers state which
  failures more data of the same kind cannot repair — claims 4
  and 5 are design failures, not size failures — and which it
  can, claim 3.
- Communication — 20 percent. All four template lines shown for
  every claim — a review that prices nothing is an opinion
  piece in this topic.

A hand–code disagreement left unnoticed fails the exercise on
correctness regardless of other marks.

**Pass mark and redo routing:** the four criteria above are
scored in points — correctness 30, interpretation 30, honesty
20, communication 20 — for a total of 100. The pass mark is 70
of 100, with no criterion below half its points. A submission
below the pass mark redoes only the sections whose criteria
fell short: a correctness shortfall redoes the failed claim's
computation by hand and in code; an interpretation shortfall
redoes the read-back of the affected claim; an honesty
shortfall adds the missing limit statement; a communication
shortfall rewrites the affected answer in words before
symbols. The honesty fail rule stands above the points: a
hand–code disagreement left unnoticed fails the exercise
outright, and the redo is then the whole exercise.
