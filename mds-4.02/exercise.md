# MDS 4.02 Tutorial Exercise — Name the Budget, Price the Fence

Every penalised fit is a constrained fit wearing a price tag,
and every active constraint has a local price. For each of the
three recorded problems below, fill in all three lines of the
translation template:

1. **Constraint or penalty twin** — the exact reformulated
   problem.
2. **Computed budget** — the numeric bound computed from the
   recorded solution (never left as "some $t$").
3. **Multiplier meaning with direction** — stated locally at
   the recorded optimum, in the problem's own units.

Convention note (carried from Part 3): ridge and lasso penalty
weights in this topic are defined against the unaveraged
residual sum of squares (RSS), so on an orthonormal design
ridge divides by $1 + \lambda$ and lasso soft-thresholds at
$\lambda / 2$.

## The three recorded problems (fictional)

1. **Problem 1 (ridge):** minimise $\text{RSS} + 4 (\beta_1^2 + \beta_2^2)$.
   Recorded solution: $(\beta_1, \beta_2) = (0.5, 1.0)$.
2. **Problem 2 (lasso):** minimise $\text{RSS} + 2 (|\beta_1| + |\beta_2| + |\beta_3|)$.
   Recorded solution: $(\beta_1, \beta_2, \beta_3) = (0.0, -1.5, 0.5)$.
3. **Problem 3 (spend cap):** a fictional forecasting fit
   minimises prediction error subject to total spend
   $x + y \le 10$ dollars. The recorded optimum sits on the cap
   with Lagrange multiplier $3$ error units per dollar.

## Provided material

- `starter.py` — the Part 3 code with the tutorial translation
  functions left blank, and the three-line translation template.
- `reference_solution.py` — the complete reference solution.
  Attempt the exercise before reading it.

## Reference answers (verified by computation)

1. **Problem 1 (ridge → constraint twin):**
   - *Constraint twin:* minimise $\text{RSS}$ subject to
     $\beta_1^2 + \beta_2^2 \le 1.25$.
   - *Computed budget:* $0.5^2 + 1.0^2 = 0.25 + 1.0 = \mathbf{1.25}$.
     The penalised optimum spends its entire implied budget.
     (Leaving the budget as "some $t$" earns half.)
   - *Multiplier meaning:* the multiplier is the penalty weight
     **4** error units per unit of squared coefficient size.
     Relaxing the squared-size budget by a small amount $\delta$
     lowers the best achievable RSS by about $4\delta$,
     **locally** at the recorded optimum.

2. **Problem 2 (lasso → constraint twin):**
   - *Constraint twin:* minimise $\text{RSS}$ subject to
     $|\beta_1| + |\beta_2| + |\beta_3| \le 2.0$.
   - *Computed budget:* $|0| + |-1.5| + |0.5| = \mathbf{2.0}$.
   - *Multiplier meaning:* **2** error units per unit of
     absolute coefficient size, locally lowering achievable RSS
     at rate 2 per unit of relaxed budget. The zero on
     $\beta_1$ is the $L_1$ diamond at work: the optimum lands
     on the face of the absolute-size budget where $\beta_1 = 0$
     — the budget's geometry, not a coincidence of the data,
     removed that feature.

3. **Problem 3 (spend cap → penalty twin):**
   - *Penalty twin:* minimise prediction error $+ 3(x + y)$
     (dropping the constant $-30$ from $3(x + y - 10)$, which
     shifts the objective without moving the optimum — note
     explicitly that it was dropped deliberately).
   - *Budget / cap:* total spend cap $x + y \le 10$ dollars,
     active at the recorded optimum.
   - *Multiplier meaning:* at the recorded optimum, one more
     dollar of cap lowers the best achievable prediction error
     by about **3 error units, locally**; equivalently, the cap
     costs the fit about 3 error units per dollar of tightness
     at the margin. Claiming this rate holds for a five-dollar
     relaxation fails the honesty line: the multiplier is a
     local derivative at the recorded point.

## Optional extension (ungraded)

In Problem 1, tighten the squared-size budget from `1.25` to
`1.15` ($\Delta t = -0.10$) and estimate the rise in the best
achievable RSS from the multiplier alone:
$4 \times 0.10 = \mathbf{0.40}$ error units as a first-order
estimate. The exact rise differs because the multiplier itself
moves as the budget moves — naming that gap is the point.

## Rubric, pass mark and redo routing

Four criteria scored in points (total **100**):

- **Computational correctness (30 points):** each budget is a
  computed number (`1.25`, `2.0`) from the recorded solution's
  own size, not a symbol.
- **Interpretation (30 points):** each multiplier is stated in
  the problem's own units with the right direction (a relaxed
  budget lowers achievable error at the multiplier's rate).
- **Honesty about limits (20 points):** every price is stated as
  local, at the recorded point; Problem 2's zero is credited to
  the $L_1$ budget's geometry, not to kind data.
- **Communication (20 points):** all three template lines shown
  for every problem.

**Pass mark:** the pass mark is 70 of 100, with no criterion
below half its points. A submission below the pass mark redoes
only the problems or criteria that fell short. A hand–code
disagreement left unnoticed fails the exercise on correctness
regardless of other marks.
