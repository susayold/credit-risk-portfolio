# Proof map and complexity audit · Stage 33

## What is now closed in Lean

The end statements are GD33.scheduleLower and GD33.randomizedLower. Slots are indexed from 0 to T−1. For each issue i choose a release r_i in (i,T], with T denoting an unobserved outcome before the end. Take any positive integer k and any nondecreasing p on the natural numbers with p(0)=0 and p(T)=k. For ordinary slot weights μ take p(n)=k times the cumulative mass strictly before n, extended constantly after T. Thus the difference p(r_i)−p(i) is exactly k times the interval mass. No optimizer, stochastic delay law or independence between different outcome labels is an input to the theorem.

The quantifier order matters. There exists an assignment of issues to k bins. For every causal action table with entries in [0,1], there exists a binary outcome vector and a binary choice per bin such that
     
    3 Σ_i min(1, sqrt(p(r_i)−p(i))) ≤ 1280 sqrt(2) Σ_i [g_i(expert)−g_i(learner)].

For finite random seeds, the right-hand side contains their weighted average. Both the stream and the binary expert are outside the seed average. Revealed outcomes may be correlated. Equality of the available labels must imply equality of the current action for each fixed seed. All other public inputs in this construction are fixed. This is stronger access than an unknown schedule because the table may be selected for that schedule.

| Module | New | Role |
|---|---:|---|
| Cube | 9 | Uniform measure on finite Boolean functions, involutive sign flips, second and fourth moments and a second moment against an invariant test |
| Signal | 5 | Symmetry with a private tie coin, sign invariance of disjoint earlier observations, clipped correlation from the moments |
| Game | 4 | Rounding a fractional choice once per bin, actual absolute error gains, summing over issues, extracting one fixed stream |
| Intervals | 4 | Normalize a positive intersection, handle zero mass with a private coin, give all occurrences in one bin the same hindsight score |
| Geometry | 5 | Find a large unit-bin overlap, construct cell coefficients, telescope energies of prefixes and slices |
| Schedule | 3 | Construct cuts, prove disjointness from earlier releases by slot positions and derive the scheduled bound |
| Randomized | 3 | Average legal actions and commute binary gain with the mean, then select the stream for any finite seed law |
| Cost | 4 | Bisection, acceptance, iteration counting and conditional bit budget |

The six GD32 declarations in Information.lean include binGain and extractStream. They were compiled again. The final statements no longer require a moment, symmetry, geometric overlap or disjointness premise from the caller. Zero-mass cuts use a private fair sign with correlation target zero. No division by a zero mass is required.

### Mapping back to Theorem 2

In the manuscript one maximizes over a compact simplex. The Lean bound is pointwise in every mass. Apply it at a maximizing mass, or take a supremum of the worst-case bound. With k=floor(log₂ K), all 2^k binary experts are available and excess columns can be repeated. Each issue requires at most one unit, so expert feasibility holds at storage zero. Both observations are elementary paper steps. For general independent random seeds, take a mean action on each binary history. The action stays in [0,1] and the gain is affine, so the deterministic theorem applies. Lean proves the explicit average for a finite seed type only. This work closes the Rademacher argument in its finite game formulation. The separate storage adversary, the full policy and the complete minimax theorem are outside this statement.

## Bit model

We counted bits on a bit-cost RAM with indexed releases and reduced fractions. Let B=2+T+K+L for L-bit rational inputs. No claim is made about polynomial dependence on log T or log K alone. The intentionally loose exponent in Section 9 follows from the following ledger.

1. The restart level is at most 2T, hence the phase length N is at most 4T². The grid M is O(K(N+1)^3)=O(B^7). Range O(N log(2K)) and progress at least 3/(4M(N+1)) give O(B^12) simplex updates per decision. The coarse bound suffices even if each solve starts afresh.
2. Restart optimization uses O(k² t^(5/2))=O(B^5) iterations and O(log B) trials per iteration. The denominator divides t times a power of two whose exponent is O(B^6). Form interval sums over this common denominator. Each trial evaluates a bounded-depth root input and rounds the gradient back to the common dyadic mesh. The scalar root search only requires a continuous coefficient with opposite endpoint signs and the Lipschitz bound. Monotonicity of that coefficient is unnecessary.
3. With b=L+ceil(log₂(2KN)), exact sums of KN local energy terms or expert fee inputs cost O(NKb)=O(B^4) bits per integer. The expert record is on the shared grid as shown in stage 32. Cash and scalar state sums use O(N²Kb)=O(B^6) bits. For gradients sum up to O(B²) fresh width-O(B^6) terms per coordinate. Round before a new solve. The O(B^8) envelope also covers the common-denominator restart calculations and fixed powers of prices. Bounded-depth products add a constant factor. A persistent unrounded recurrence of products of previous actions would invalidate this reasoning.
4. Recomputing all interval energies across all anchors can use O(N²K) operations per evaluation. Replaying every refund in one batch against all earlier issues also costs at most O(N²K). O(B^6) primitives per evaluation covers those scans, power-of-two searches, dot products and comparisons. Count root extraction, reduction and integer arithmetic as primitives on integers of the above width. Schoolbook long division with Euclidean reduction and bitwise integer square root admit a conservative cubic budget per primitive.
5. The envelope is O(B^(1+12+6+3·8)) = O(B^43). The four Lean statements in Cost.lean verify the local inequalities and **the final implication given the cost hypotheses**. In bitBudget scale B by an absolute constant to absorb constants before using the exact inequalities. This is neither a sharp exponent nor a compiler-level complexity proof.

## Independent exact checks

checks.py implements the restart optimizer on all truncated schedules for t=2 through 5 and k<t, plus selected longer patterns. It tests the old direction at the trial point, a lower bound on actual ascent using directed rounding, and divisibility of the denominator after every update. The returned certificates are checked against the universal floor and the known values for prompt and censored extremes. Interior cases do not have a certified independent optimum.

The rational ledger stress test uses K=4,6 and N=6,12,24 with input widths 9,31,97. It deliberately supplies grid weights and dyadic scalar choices, keeping rational prices and replays exact. It accumulates true fees to stress bit sizes. It does not generate the weights using the simplex solver. Reported bit widths use the greater of absolute numerator and denominator bit lengths without a sign bit. The largest cumulative width was 109,173 bits. This demonstrates a potential engineering bottleneck, not a lower bound for every policy. See results/tests.json.

The compiler reports allow only propext, Classical.choice and Quot.sound. Reusing a verified arithmetic lemma does not make the whole implementation verified. The prior 85 results and the current 37 share one research workflow. External review remains outstanding.
