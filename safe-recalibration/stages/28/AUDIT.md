# Internal technical review · GD28

The reviewed GD27 commit is 41ecd27fa5d245394218ab680b002c903e252e8b. The LaTeX blob compared with the local parent is 8590cf75ea700448a34a9a6cb8e7ee2705e0041e. All tests are synthetic. All algebra and implementations here await external review.

## 1. Attempts to break the inherited results

**Proposition 21.** In the alternating batches of length L, after the 2L warm-up both experts have identical full balances whenever $0<h\le2L$. The outcome in an entire batch is constant. A permutation of its releases therefore leaves the sequence of cumulative released score differences unchanged. It permutes which item sees each release weight, but the issue weight is constant in its batch. Thus neither regret nor the sum of distances changes. With $P=2L-1$ and $\delta=\sigma(1/64)-1/2$, the identities $PL\delta$ and $2P(L-1)\delta$ survived 36 combinations of L, capacity and release order. The event distances need not remain equal to L under permutations. The paper restricts that equality to index order. This extension uses constant outcomes within each batch. The proof does not extend this symmetry to heterogeneous batches.

**Theorem 22.** Index issues and releases by $a_i,c_i$. The closed interval $[a_i,c_i]$ is required by the pre-event solve. Mapping a release to the following issue would already put the first next-round feedback outside $[1,1]$. Pushing mass to the most recent issue and lifting to issue events give opposite inequalities for clipped complexity. The tests check both inclusions for every item and slot in the exact paths. The release gradient cannot use the current label. It enters at $c_i+1$. Using only $w_{c_i}$ throughout would silently lose a movement term. The cash book is different, since original releases are known before the issue. The previous transition is charged once even on departure. In particular a fresh issue cannot pay for the preceding transition.

The earlier 2,420-path GD27 audit and 308-run reproduction were rerun unchanged. The new audit separately computes gradients for the new algorithm. Neither checks arbitrary inputs. An internal reconstruction is weaker than an independently authored proof.

## 2. Proof details for Theorem 23

### A changing scale for very large input capacities

Use a clipped price with primitive
\[
 P_B(x)=\begin{cases}
 -B/2 & x\le -B,\\
 x+x^2/(2B) & -B<x<0,\\
 x & x\ge0.
 \end{cases}
\]
For a fixed argument this is nonincreasing as B grows. At the join x = −B the two scale derivatives agree. At a record increase the derivative with respect to the record equals zero, since the argument is nonnegative. The price is 1/B-Lipschitz. Begin at zero, change scale before the event, change weights at the old record after the event, then raise the record. With $b_s=\min(h,s)$ and $u=\lceil\sqrt k\rceil$, the post-event balance lies between 0 and $b_s$ because there have been at most s credits. Centering and the energy inequality imply $|\langle C_s,\Delta_s\rangle|^2\le b_s^2 e_s$. The local remainder paid is at most $b_se_s/(2u)$. The terminal potential shortfall is at most $b_Eu/2$. The negative regularizer remainder covers the former after multiplying by epsilon. This avoids a number of grid points proportional to the numerical value of h. The new price is a surrogate with a separate proof. It does not compute the old logistic price exactly.

### Rounded energy and threshold queue

For each clock let $Q_{a,s}$ be exact cumulative interval energy through slot $s-2$ and q the same sum after upward rounding of each transition at r on a denominator greater than $(r+1)^6$. Then $0\le q-Q_{a,s}\le\sum_{r\ge a}(r+1)^{-6}\le1/(5a^5)$. This includes the last transition on the interval. Let $A$ be the least dyadic power at least $\sqrt{1/a+q}$. The scale uses capped A for every earlier anchor, including archived contributions. The gradient uses A without a cap only while q is below one and the interval is live. In particular q=0 need not contribute zero to the scale. The extra term is covered because $\sum_{a<s}a^{-1/2}\le2\sqrt{s}$.

The parity argument in Lemma 7 uses the rounded energies as upper bounds on actual transition costs. If an interval crosses one early, use that rounded crossing in the proof. Before crossing the same bound holds by monotonicity of the width, and after crossing at most two terms remain enabled. The final capped-root sum on the rounded energies differs from the true one by $O(\sum_a a^{-5/2})$. The scalar argument uses the rational distances from Section 9. The positive scale terms gain at most a constant multiple of W plus $O(\sqrt E+k)$. The negative terms dominate those for the true W. The original crossing argument only uses the true W and actual energies. A jump in the rounded proxy does not need a separate overlap estimate.

For a live start a, store the global cumulative energy at birth as offset p. With cumulative energy S, the width increases when $S>p+A^2-1/a$. Disable the gradient at $S\ge p+1$. Using a weak inequality for both is wrong. For example a=8 and q=1/8 give A=1/2 exactly. A positive additional increment changes A to one. At equal heap keys process inclusive saturation before strict crossings. A stale node is ignored. At most $O(\log(2T))$ width changes per start imply $O(T\log^2(2T))$ total heap comparisons. This excludes gradient scans, grouping, bit costs, replay and solver steps. Worst-case distinct groups can be as numerous as the outstanding labels.

### Rational solve and bit complexity

At current weights w let the linear scores be the gradient of the convex portion. The tangent plus the unchanged negative separable regularizer is a lower model touching the objective at w. The derivative in Section 9 is increasing, continuous and piecewise affine. For the dual multiplier the derivative of total inverse mass with respect to decreasing multiplier increases by $1/K$ at each coordinate's first knot and $2^{l-1}/K$ at knot l thereafter. No coordinate can exceed one before the total reaches one. Thus a sort and linear interpolation determine the exact maximizer. This solves the lower model only. Rounding its weights down and assigning the missing units to the largest fractional remainders keeps zeros fixed and errors below $1/M$. On the positive support all first derivatives coincide. The rounding loss is at most $K^2\theta_s/(2M^2)$.

A failed gap test supplies a positive coordinate and a receiving coordinate whose partial difference exceeds $\tau=1/\lceil\sqrt s\rceil$. Nested power-of-two grids leave the old point feasible for a transfer of $1/M$. The model gains at least $\tau/M-K\theta_s/M^2$. Subtracting the rounding loss still gives $\tau/(2M)$ since $M>256K^2(s+1)^2$ and $\theta_s\le4(s+1)$. At most $O(M(s+1)^{3/2}\log(2K))$ sweeps per event follow from the bounded objective range. This is a conservative termination bound.

Let $D$ be the product of all denominators in the input prefix including the parameters. It has $O((KT+T+1)L)$ bits. Charges and replay balances are sums, differences or selections of rational quantities. The weights have nested dyadic denominators of logarithmic bit length. Scalar prices use logarithmically many dyadic bisections by the derivative bound. Exact gains, cash, records and score denominators therefore divide D times a power of two of polynomial bit length. Rounded energies and widths are dyadic. Before rounding, one energy contains K rational summands with logarithmic input widths. A gradient adds at most O(T) short anchor terms per coordinate. The integer kernel multiplies their denominators only within a partial, with bit lengths adding. The knot solve combines at most $O(K\log K)$ such entries by linear operations and division by a bounded integer rate. Unrounded results do not recurse across sweeps. This proves polynomial total bit cost under the signed rational input model. Measured state lengths exclude temporary products.

### Integer kernel

If the grid numerators are z and y and the width is p/q, set $d=Kq|z-y|$ and $b=p(Ky+M)$. The correction derivative is $\operatorname{sgn}(z-y)d(d+2b)/(d+b)^2$. Each multiplicity multiplies the numerator. The exact integer accumulator uses one Fraction normalization at the end of a partial. Distinct widths and anchors are never merged unless both match. The tested agreement is also supported by this identity. It gives no asymptotic speedup for all paths.

## 3. What a referee still needs to check

* Theorems 1–2 and Lemma 3. Recheck the quantifiers on observable histories when the input prior is removed. The extension by zero is valid on the first unseen continuation because released charges cannot increase reservations. The proof of compactness over histories still needs specialist review alongside the lower witnesses.
* Proposition 4 and Lemmas 5–7. The skipped-run opening charges require the idle-streak condition. The lagged anchor must include the transition at departure. Doubling the dyadic width affects the endpoint error, not the lower bound on the curvature scale.
* Results 8–13. Check the separate scalar clocks, in particular upper-only projection for Lemma 11 and true-prefix padding at phase changes. In the rational certificate a numerical approximation to a different trajectory would not control a discontinuous cash test.
* Results 14–19. Decoder restrictions are substantive. The source examples and their encoded guarantees do not rule out an arbitrary adaptive decoder. The predetermined-alphabet lower bound concerns a prescribed alphabet independent of advice.
* Results 20–23. Fixed-price batch failure, arbitrary-schedule correction and rational implementation require distinct controllers. Theorem 23 shares the order from the small-capacity branch. It does not replace the full three-regime minimax argument.

This pass focuses on dependencies and failure conditions. There is no claim that every inherited proof was proved again from scratch.
