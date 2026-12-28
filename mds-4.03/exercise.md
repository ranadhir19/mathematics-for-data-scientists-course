# MDS 4.03 Tutorial Exercise — Price the Difference in Nats

You are given one recorded true distribution over three
outcomes and two candidate models. Compute each model's KL
divergence **from the truth to the model** term by term, then
fill in all four lines of the pricing template:

1. **Term-by-term divergence for each model** (in nats, from
   truth to model — state direction and units).
2. **Difference in nats per observation** (Model B minus Model A).
3. **Difference scaled to 1,000 observations** (in nats).
4. **Matters-or-not verdict with its reason**, tied explicitly
   to the scale of observations.

A divergence quoted without direction (truth to model), units
(nats), or scale is only a third of a quote in this topic.

## Provided distributions (fictional)

- **Truth ($p$):** `(0.6, 0.3, 0.1)`
- **Model A ($q_A$):** `(0.55, 0.35, 0.10)`
- **Model B ($q_B$):** `(0.40, 0.40, 0.20)`

## Provided material

- `starter.py` — the Part 3 code with `kl(...)` left blank,
  the three distributions, and the four-line pricing template.
- `reference_solution.py` — the complete reference solution.
  Attempt the exercise before reading it.

## Reference answers (verified by computation)

- **Truth entropy floor:**
  $H(p) \approx \mathbf{0.8979\text{ nats}}$ per observation.

1. **Model A — $D_{\text{KL}}(p \parallel q_A)$ (truth to Model A):**
   - *Term-by-term (nats):*
     $0.6 \ln(0.6/0.55) \approx +0.05221$,
     $0.3 \ln(0.3/0.35) \approx -0.04625$,
     $0.1 \ln(0.1/0.1) = 0.0$.
   - *Total divergence:* about **0.00596 nats** per observation
     (about **0.0086 bits**).
   - *Cross-entropy:* $H(p, q_A) \approx \mathbf{0.9039\text{ nats}}$
     — sitting almost on the truth's 0.8979-nat entropy floor.

2. **Model B — $D_{\text{KL}}(p \parallel q_B)$ (truth to Model B):**
   - *Term-by-term (nats):*
     $0.6 \ln(0.6/0.4) \approx +0.24328$,
     $0.3 \ln(0.3/0.4) \approx -0.08630$,
     $0.1 \ln(0.1/0.2) \approx -0.06931$.
   - *Total divergence:* about **0.08766 nats** ($approx 0.0877$
     nats) per observation (about **0.1265 bits**).
   - *Cross-entropy:* $H(p, q_B) \approx \mathbf{0.9856\text{ nats}}$.
   - *Largest relative error:* the rarest outcome — Model B
     predicts `0.20` against `0.10` true, a **doubling**
     (log-ratio $\ln(0.1/0.2) = -\ln 2 \approx -0.6931$ nats).
     Divergence weights each outcome's log-ratio by the
     probability the world spends there.

3. **Difference and verdict:**
   - *Per observation:* $D_{\text{KL}}(p \parallel q_B) - D_{\text{KL}}(p \parallel q_A) \approx \mathbf{0.0817\text{ nats}}$
     (about 0.082 nats per observation, from truth to model).
   - *Scaled to 1,000 observations:* about **81.7 nats** (about
     82 nats) of extra surprise.
   - *Verdict:* negligible only for a handful of observations;
     at any production scale (1,000 observations and up), 81.7
     nats of extra surprise **matters** substantially.

## Optional extension (ungraded)

Express each model's cross-entropy against the truth as a
**perplexity** ($e^{H(p, q)}$ with $H$ in nats):

- Truth floor: $e^{0.8979} \approx \mathbf{2.45}$
- Model A: $e^{0.9039} \approx \mathbf{2.47}$
- Model B: $e^{0.9856} \approx \mathbf{2.68}$

Perplexity reads as the effective number of equally likely
outcomes the model is choosing among; Model B's gap over the
floor is the same KL divergence in multiplicative form.

## Rubric, pass mark and redo routing

Four criteria scored in points (total **100**):

- **Computational correctness (30 points):** each divergence is
  computed term by term (about `0.00596` and `0.0877` nats),
  not quoted from a library call alone.
- **Interpretation (30 points):** difference stated in nats per
  observation with its direction (truth to model), and Model B's
  doubled rare outcome (`0.2` vs `0.1`) named as its largest
  relative error.
- **Honesty about limits (20 points):** every price carries its
  units and scale; the matters verdict is tied to a stated
  number of observations, never asserted in the abstract.
- **Communication (20 points):** all four template lines shown.

**Pass mark:** the pass mark is 70 of 100, with no criterion
below half its points. A submission below the pass mark redoes
only the criteria that fell short. A hand–code disagreement
left unnoticed fails the exercise on correctness regardless of
other marks.
