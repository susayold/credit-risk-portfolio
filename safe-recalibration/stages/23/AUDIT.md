# Stage 23 technical audit

Internal review, 29 December 2026. Parent 53aa7fc8d4eafc5e77bbd5f911999b4ac8275635. The English preprint contains the complete new Theorem 18 in §11.1. The statements below specify what the attempts to falsify it actually cover.

## 1. Attack on Proposition 17

| Attempt | Conclusion |
|---|---|
| Give the decoder all expert actions, weights and private randomization | Condition on the past and the coins used to date. The present bad bit still has probability \(q\). Expected fees equal \(q\) times expected actions. Full reservations imply actual cumulative fees at most \(n\). |
| Use a different hindsight comparator after the wait | The first four gain 1 each throughout the all-one tail. A maximizer among them has final gain \(G+3n\). For arbitrary tails the encoded bound uses a separate upper estimate against **each** column. |
| Pay for the wait from the wrong surplus | \(H\) must be the sum of the unscaled averages of gains. Gain at the averaged action can be larger. At \(z=1\), half weight on 0 and 2 gives mean gain 0 and barycentric gain 1. Spending the latter surplus in the encoded proof is invalid. |
| Treat the zero expert as null | On the wait a zero expert receives 1/2 and null receives 0. A wait of length \(L\) would lose \(L/2\) in encoded reward before mixing if null replaced this expert. |
| Round up or spend the entire surplus twice | The floor ensures \(L\le[H-G]_+\) and \(G+L\ge H-1\). Adding one to the wait can cost one extra unit. The proof makes no second use of an already spent surplus. |
| Delay the last label across the block boundary | This can make the proposed stopping rule noncausal. Next-round release, including the last label, is an explicit assumption. The proof does not establish a result for arbitrary schedules. |
| Remove zero preservation | An advice-aware decoder can ignore the source and use the unrestricted theorem. This refutes extending the linear lower bound to every decoder. |

The old source has two zero columns in the first block, a representative in Hedge and a separate null action. The new source uses six experts and five distinct roles before the switcher is added. For the new family the fixed expert tracking the clipped fair account prevents a loss of order \(n\) when the restriction weakens. Comparing only with the rotating columns would leave that term uncontrolled.

For any extra intervention budget, define \(U=\sum_{\rm wait}[a_t-v_t-\lambda(1-v_t)]_+\). On the all-one tail the lower proof remains true after subtracting \(U\) pathwise, and hence \(\mathbb E U\) in the expectation. In particular sublinear extra intervention cannot remove the linear obstruction for fixed \(\lambda<1\). A fixed multiplicative ceiling is covered by taking a smaller positive tail step. Neither conclusion identifies a trajectory of the Braverman et al. algorithm. Arbitrary encoded sources meeting just the two guarantees need not be outputs of that controller.

### Executable challenges

- repair.py enumerates \(2(2^3+2^6+2^9+2^{12})=9360\) block histories using a separate recurrence. The old family triggers 60 waits, the new one zero. The all-good positive construction waits 33, 212 and 993 steps at \(n=128,512,2048\). The longer trials all enter the wait. Floating point checks only diagnose the Hedge proof. Exact positivity follows from the positive weight on the clipped expert in real arithmetic.
- In 28 additional rational cases a forward distribution over balances verifies the reflection bound exactly with bad probability \(2/5\) and target \(5/2\). This tests the identity with a rational surrogate. The proof at \(1/\sqrt6\) uses conditional moments directly.
- For each long run, the example decoder clips the fifth expert to the headroom ceiling in block one. It tracks the fifth expert's **virtual** account. In the tail it plays the ceiling, which is at most one. The two-action restart weights are evaluated analytically for all-one tails. The first-block fees of this decoder cannot exceed those of the virtual expert. This diagnostic decoder does not implement the minimax upper proof.

| n | lambda | lower expression, rounded | sample mean regret |
|---:|---:|---:|---:|
| 10000 | 0 | 311.63 | 1079.39 |
| 40000 | 0 | 2144.30 | 3673.48 |
| 40000 | 0.5 | 1010.91 | 1770.72 |
| 40000 | 0.9 | 104.20 | 350.63 |
| 40000 | 0.99 | −99.81 | 35.06 |
| 40000 | 1 | −122.47 | 0.00 |

Sixteen seeds per size, identical histories across ceilings. Negative expressions are uninformative. The fair-bit prior supplies the independent square-root term. The lower expression concerns the worst stream by averaging. It need not hold on a sampled stream. Regret zero in the last row gives no uniform guarantee.

## 2. Rational potential

Use the intermediate branch of §8.3, \(x=1+(J-Y)/B\ge1,\ a=Bx,\ z\in[0,h],\ -3\le d\le2\), and \(z'\le\min(h,z-d+e)\). Only refunds have \(e>0\), with \(d\le0\). With the old record fixed and new balance replaced by \(z-d\), the exact remainder after the tangent is
\[
 -d^2(a^2-3az+2dz)/(Bx^3(a-d)^2).
\]
This follows by putting the two fractions over a common denominator. At \(B\ge12\max(1,h)\), \(3az+6z\le a^2/4+a/2<a^2\). The defect costs at most \(e\), since the inverse square on a refund is at most one. At a record crossing integrate the nonpositive record derivative at the **actual** nonnegative balance. Cash discounts are set before refunds using issue-time data. The proof must bound the discrepancy between these discounts and later prices.

### Additional analytic result with the cap retained

The same local tangent inequality holds for \(B\ge3\max(1,h)\). A defect can be charged separately by the Lipschitz property of the cap. A nonnegative increment needs only \(a\ge3h\) in the preceding identity. Put \(d=-t\) otherwise, so \(0\le t\le a\).

1. If \(z+t\le h\), the polynomial is at least \(a^2-(3a+2t)(h-t)\ge0\), using \(h\le a/3\).
2. On the capped interval \(z\in[\max(0,h-t),h]\) the remainder is affine in \(z\). At the left endpoint the previous calculation applies, or \(z=0\) and the uncapped bound suffices. At the right endpoint the remainder times \(x^2\) equals
\[
 -at/(a+t)+ht^2(3a+2t)/(a(a+t)^2).
\]
For \(t>0\) use \(h\le a/3\) and \(2t^2\le3a^2\). The case \(t=0\) gives equality.

Conversely if \(B<3h\), choose \(z=h\), \(x>1\) near 1 with \(Bx<3h\), then a sufficiently small positive \(d<J-Y\). There is no record crossing and the polynomial is negative. At \(B=5/2,h=z=1,J=0,Y=-1/16,d=1/32\) the excess is exactly \(27100/452190681>0\). This refutes a universally quantified **local** inequality. The state need not be reachable under a particular policy. There is no claim that the floor \(B\ge3\) for tiny capacities is sharp.

With the factor 3 in place of 12 in the intermediate scale, use \(18\) in place of \(9\) in the refund oscillation bound since \(6+36h/B\le18\). Now \(\epsilon\sqrt{hN}/B\le1/3\), \(\alpha\le2/3\) and \(m+\epsilon m(1+2h/B)\le8<12\). The weight discrepancy cost has the same order and the negative energy coefficient stays fixed. Rounding the root upward preserves these bounds. The main theorem and timed implementation retain the original 12. The separate reduced.py check of 42 paired inputs had zero violations, with median regret 107.64 at T=1024 versus 96.67 with 12. Lowering the sufficient constant did not improve this case.

potential.py covers 42,390 exact event identities, 24,960 defect cases and 1,564 record crossings. In 816 cases at the reduced scale the uncapped tangent fails. All capped cases pass.

## 3. Bit model and implementation

Write \(b=L+\lceil\log_2(2KN)\rceil\) per phase. The lengths below are upper bounds on numerator and denominator, up to absolute factors.

| Quantity | Bound and dependency |
|---|---|
| Replayed balances | Each charge is a sum or selection of input rationals, including gains computed as a minimum. The denominator divides the product \(P\) of the input denominators, each occurrence once. Resetting to the cap preserves divisibility. |
| Weighted charges, Y and J | Weights use the common grid M. Every increment has denominator dividing \(PM\). Records are maxima. Width \(O(NKb)\). |
| Reciprocal and current action | \(B/(B+J-Y)\) is a ratio of two integers of this width. Fixed powers, \(z\) and current scalar terms give \(O(NKb)\). No price product is propagated into the expert account. |
| Cash and scalar accumulator | Up to N actions with different denominators, bounded sums and projections. The next bisection emits a fresh dyadic scalar. Width \(O(N^2Kb)\). |
| Interval energies and widths | At most NK grid terms per sum, \(O(NKb)\) bits before upper square-root rounding. The grid widths then use \(O(b)\). |
| Exchange code | A partial gradient contains the current score and up to N grid correction factors. refresh rebuilds products from scratch. The unreduced products in the K-coordinate scan cost at most \(O(NK^2b)\) bits. A scan plus refresh takes \(O(K+N)\) arithmetic operations after setup. |
| Restart | At prefix t with \(k<t\), curvature \(O(k^2t^{5/2})\) and active gap \(\Omega(\sqrt t)\) give accepted step \(\Omega(1/(k^2t^2))\). Gain is \(\Omega(1/(k^2t^{3/2}))\), so there are \(O(k^2t^{5/2})\) iterations. The common denominator starts at t and gains \(O(\log(2t))\) bits per iteration. |

The simplex transfer count is \(O(MN^{3/2}\log(2K))\) per solve. All phase lengths are \(O(T^2)\). Delayed replay, bisection and decision counts are polynomial as well. Integer arithmetic on the listed lengths gives polynomial bit time in the explicit horizon, K and input width. This proof does not give a practical small-memory bound or a polynomial bound in \(\log T\). The Hedge construction for Theorem 18 is separate from the rational policy theorem.

precision.py tests 42 configurations, 1,152 decisions, K in {4,5}, denominator generation widths 12, 31, 61 and nonuniform releases. At T=48, K=4, width parameter 61, the intermediate action reached 15,036 bits, cash 179,428 and scalar accumulator 150,076. Inputs in this stress set are below one, so the cap often pins expert balances. The rotating benchmark complements this test. Return-local probes sample selected variables only through T=32. These measurements do not bound all temporaries or identify a tight exponent.

## 4. Novelty and falsifiability

Blum and Shao (2020), Theorem 1, also use a two-phase obstruction. Their adversary varies the continuation to compromise primary or secondary loss. Our constructed source spends encoded surplus while a hard ledger and a proposal-relative restriction act simultaneously. The two-block idea alone carries little novelty. The pinned positive family and the uniform rate are the specific candidate contribution. Neither the screen of movement-budget tracking nor the screen of learning-augmented competitive ratios establishes priority. See references.csv for manuscript citations. Private reading inventory includes screening notes.

A decisive challenge would be a theorem for a specified pacing controller that couples its reachable surplus to future low proposals, or a transformation preserving both regret and prefix feasibility at the same joint parameter scale. The present examples leave both routes open. A second implementation by the same workflow and an internal adversarial review are not independent peer review.
