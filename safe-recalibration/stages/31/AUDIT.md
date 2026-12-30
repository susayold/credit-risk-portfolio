# Stage 31 · What the formal statements prove

Read the quantified types in lean/ alongside this map. A theorem checked under a hypothesis supplies no certificate that the paper's algorithm meets that hypothesis. All 31 additions are local or abstract theorems. Audit.lean retains 30 prior lemmas. The count is an inventory, not a measure of proof completeness.

## Probability.lean · Section 3 · 12 declarations

Take a finite prior on streams and remove zero-mass points. Index the pre-issue history at paper time i by tag (i−1). Indexed persistent observations refine the partition, including information conveyed by a missing release. Tags can be arbitrary finite class numbers. No independence is used.

1. atomMass and conditionalProjection give the ratio formula on each class and its integral identity against all class-constant tests. projectedInnovation and innovationKnown apply to two projections of the SAME hidden quantity. For the balance update this is the true balance B_i, projected before issues i and i+1. Using B_(i−1) in one of these projections would add drift.
2. stopKnown applies to the sum of predicted overflows through i−1. The test is strict. A crossing update is kept. At zero threshold nonnegative past sums exclude every update. posteriorContrast gives the single-coordinate signed posterior identity in Lemma 3, conditional on the chosen release projection and sign test.
3. recordStep, potentialStep, potentialLower and meanSquare support stoppedMax. At fixed x the record term is (m−x)². Setting a broken record to x reduces it. The opposite quadratic terms in x and z cancel the squared innovation. The remaining coefficient of the innovation is measurable before the update.
4. atomMax composes the actual class averages, derives centering and proves adaptedness of X, M and Z by induction. It concludes (E M_n)² ≤ 8h Σ E c_i. The bound concerns the running positive maximum, including zero. Here c in Lean is the nonnegative drift allowance q* in the paper, distinct from the paper's forecast c. The signed drift b is already stopped. The time functions are defined on all natural numbers. Continue finite paths with constant tags and states, zero hidden values, drift and allowance after the last update.

The application still supplies normalized positive weights, refining tags, measurability of past and drift, the recursions, the balance box and b ≤ c. The identification of the true replay and forecast with these inputs, overflow accounting, random release histories, information estimates and the final expected regret bound require mathematical review.

## Minimax.lean · Section 3 · 5 declarations

For a finite set of streams I, let X consist of feasible action tables on the union of observable histories. Use a single coordinate whenever histories coincide. The loss vector subtracts the stream-specific target from regret. Coordinatewise convexity gives Mixable, and compactness makes the upper image closed. closedUpper and convexUpper formalize the image properties. weightExtension removes the normalization condition including the zero functional. finiteMinimax uses strict separation, checks the sign on each coordinate ray and obtains a deterministic table satisfying every bound.

simultaneous permits a different compact domain for each finite list. The global domain must be compact, each stream's good set closed and finite witnesses extendable on the same finite set. It concludes simultaneous feasibility by the finite intersection property. For the paper this is a fixed horizon. The global product is over exogenous observable histories. Zero padding outside a finite list preserves that list. Zero-mass streams in a prior require an additional feasibility argument using observable charged prefixes and zero continuation.

The formal statement assumes the Bayes inequality for every normalized prior. It does not prove the numerical rate, the lower adversaries, the game-specific topological hypotheses, the phase restart argument or an efficient selection procedure. Theorem 10 is a separate constructive argument.

## Bits.lean · Section 9 · 14 declarations

- widen, productWidth, sumWidth, reciprocalWidth, batchWidth and nestedWidth bound positive denominators and absolute signed numerators strictly below powers of two. An encoding may add a sign bit. The reciprocal lemma requires a positive numerator. With at most N blocks of KN terms of width b the explicit width is 1 + N(2 + KN(b+1)). This statement assumes a fresh width bound per term.
- dyadicWidth, updateFraction and bitCap control denominator growth and natural number bit sizes. The dyadic identity is an equality over the reals with integer data. The iteration still has to supply the exponents and numerator bounds. rootSpec verifies the least nonnegative integer r with a ≤ br² for b positive. Include the squared mesh factor in a.
- aboveBounds and gridSize control the power-of-two mesh. transferCount and gridTransferBound telescope objective changes. If 3 ≤ 4M(N+1)Δ at each transfer and total improvement is bounded by R, then 3n ≤ 4096K(N+1)^4 R. This is a bound on transfers.

A full machine-cost proof needs an invariant for every rational expression including common denominators, resets, line search, solver calls and integer arithmetic cost. Repeated squaring of a previous denominator would invalidate the fresh-input argument. No theorem here certifies the Python implementation or a Turing machine runtime.

## Regression evidence

The 108 configurations cross two horizons, three capacities, three release rules, two weighting rules and three stopping thresholds. They include a release rule depending on a hidden outcome. The finite experiment uses a synthetic hidden process with an explicit allowance. It does not run the manuscript's whole prediction game. Counts refer to configurations and prefixes, which share paths. See results/checks.json.

A deliberately anticipative rule selects the positive innovation of a fair sign and gives bias 1/2. The JSON field future_stop_bias counts one detected failure. With only the loss vectors (−1,1) and (1,−1), the best expected loss is −|2p−1| for every prior p, while each pure vector fails one constraint. This illustrates the role of convex mixing. The code also checks 101 prior weights, 756 integer-root cases and 264 unreduced ledger bounds. These are regression checks, separate from kernel elaboration.
