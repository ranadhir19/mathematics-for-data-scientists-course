# MDS 4.01 Tutorial Exercise — Name the Pathology, Name the Remedy

You are given three recorded gradient-descent traces. For each
trace, fill in all three lines of the diagnosis template:

1. **Pathology** — what is happening (or that nothing is broken).
2. **Computed proof** — the exact per-step contraction/growth
   factor or curvature ratio, computed from the function and
   step size and verified against the recorded numbers.
3. **Remedy with priced setting** — a concrete setting priced
   against the curvature cap (not an unpriced instruction to
   "tune the learning rate").

A diagnosis that names "reduce the step" without pricing the
curvature cap earns half its marks. A hand–code disagreement
left unnoticed fails the exercise on correctness regardless of
other marks.

## The three traces (fictional)

- **Trace A (`trace_a.csv`):** $f(x) = x^2$, start $x_0 = 3$,
  step size $\eta = 1.2$. Recorded points: `3`, `-4.2`,
  `5.88`, `-8.232` with losses `9`, `17.64`, about
  `34.57`, about `67.77`.
- **Trace B (`trace_b.csv`):** $f(x, y) = x^2 + 100 y^2$,
  start $(5, 1)$, step size $\eta = 0.004$. Recorded:
  - step 0: point `(5, 1)`, loss `125`
  - step 10: point `(4.6141, 0.0000)`, loss `21.29`
  - step 50: point `(3.3462, 0.0000)`, loss `11.20`
  - step 100: point `(2.2394, 0.0000)`, loss `5.01`
- **Trace C (`trace_c.csv`):** $f(x) = (x - 4)^2$, start
  $x_0 = 0$, step size $\eta = 0.01$. Recorded: the point
  improves every step and after 20 steps sits at about
  `1.3296` with loss about `7.13`.

## Provided material

- `trace_a.csv`, `trace_b.csv`, `trace_c.csv` — the three
  recorded traces.
- `starter.py` — the Part 3 code with the trace-diagnosis
  functions left blank, and the three-line diagnosis template.
- `reference_solution.py` — the complete reference solution.
  Attempt the exercise before reading it.

## Reference answers (verified by computation)

1. **Trace A — Step too large (diverging):**
   - *Computed proof:* the curvature is $L = f''(x) = 2$, so the
     per-step factor is $1 - 2(1.2) = -1.4$. Because $|-1.4| > 1$,
     every step flips sign and grows $|x|$ by 40%, multiplying
     the loss by $(-1.4)^2 = 1.96$: `9`, `17.64`, `34.5744`,
     `67.7658`. The gradient pointed downhill at every step;
     the step overshot the minimum and landed higher on the far
     wall. (Honesty limit: a trace alone cannot distinguish a
     too-large step from a mis-signed gradient without knowing
     the function.)
   - *Priced remedy:* curvature is 2, so monotone descent needs
     $\eta < 1/2 = 0.5$ and any convergence needs $\eta < 2/L = 1.0$.
     A step of $\eta = 0.4$ gives factor $1 - 0.8 = 0.2$ and
     reaches loss below `0.001` within 4 steps (loss
     $\approx 0.000576$ at step 3, $\approx 0.000023$ at step 4;
     comfortably under 5 steps).

2. **Trace B — Ill-conditioning:**
   - *Computed proof:* the Hessian eigenvalues (curvatures) are
     $2$ along $x$ and $200$ along $y$, a curvature ratio of
     $200 / 2 = 100$. The step $\eta = 0.004$ is forced by the
     steep direction, giving steep factor $1 - 200(0.004) = 0.2$
     ($y$ is effectively zero by step 10: $0.2^{10} \approx 10^{-7}$),
     while the shallow factor is $1 - 2(0.004) = 0.992$, leaving
     $x \approx 3.3462$ and loss $\approx 11.1971$ at step 50,
     and $x \approx 2.2394$ and loss $\approx 5.0150$ at step 100.
   - *Priced remedy:* rescale $y$ by a factor of 10 ($\tilde{y} = 10 y$,
     so the two curvatures equalise at 2 and 2), or use an
     adaptive method (Adam) that scales each coordinate by its
     own gradient history, or momentum — stating the price of
     each. Simply raising the step is not a remedy: at
     $\eta = 0.006$ the steep factor becomes $1 - 200(0.006) = -0.2$
     (overshooting and oscillating across zero), and for any
     $\eta > 2/200 = 0.01$ the steep factor has magnitude above 1
     and $y$ diverges by oscillation.

3. **Trace C — Step too small (crawling, nothing broken):**
   - *Computed proof:* curvature is $2$, so distance to the
     optimum $x^* = 4$ shrinks by $1 - 2(0.01) = 0.98$ per step.
     After 20 steps, distance is $4 \times 0.98^{20} \approx 2.6704$,
     so $x \approx 1.3296$ and loss $\approx 7.1312$. Every step
     is honest; closing 99% of the distance ($0.98^k \le 0.01$)
     takes $\lceil \ln(0.01)/\ln(0.98) \rceil = 228$ steps (and
     to reach loss $\le 0.01$ from loss $16$, i.e. distance
     $\le 0.1$, takes $\lceil \ln(0.025)/\ln(0.98) \rceil = 183$
     steps; closing 99.9% takes 342 steps).
   - *Priced remedy:* curvature is 2, monotone cap is $0.5$.
     A tenfold step $\eta = 0.1$ gives factor $0.8$ and closes
     99% of the distance in $\lceil \ln(0.01)/\ln(0.8) \rceil = 21$
     steps. Honesty line: no pathology of direction or
     conditioning is present — the only fault is the step price.

## Optional extension (ungraded)

Re-run Trace B with the $y$ variable rescaled by a factor of 10
($u = 10 y$, so $f(x, u) = x^2 + u^2$, start $(5, 10)$) and
report the step count to reach loss below `0.01` at the same
step size $\eta = 0.004$ (or at a rescaled step size such as
$\eta = 0.1$, now safely below the equalised cap $0.5$), against
the unscaled run's count. On the rescaled function, both
per-step factors are equal, so the loss falls as one geometric
sequence instead of two.

## Rubric, pass mark and redo routing

Four criteria scored in points (total **100**):

- **Computational correctness (30 points):** each proof is a
  computed factor or ratio (`-1.4`, `100`, `0.98`), not an
  adjective.
- **Interpretation (30 points):** each verdict ends in a remedy
  whose setting is priced against the curvature cap, not a
  direction to "tune".
- **Honesty about limits (20 points):** states what a trace
  cannot show (Trace A alone cannot distinguish a too-large step
  from a mis-signed gradient without the function; Trace C's
  honesty is that nothing is broken).
- **Communication (20 points):** all three template lines shown
  for every trace.

**Pass mark:** the pass mark is 70 of 100, with no criterion
below half its points. A submission below the pass mark redoes
only the traces or criteria that fell short. A hand–code
disagreement left unnoticed fails the exercise on correctness
regardless of other marks.
