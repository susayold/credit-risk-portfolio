# Technical review and attempted falsification

Parent 245597b683a28ae1c6d0dcaa225ba915be36cc23. This is an internal derivation and a new set of checks. The proof tests were built separately from the prior test scripts. They use the archived policy as a system under test. The precision harness deliberately reuses GD23 input generation. No external reviewer has signed off. All numbers concern synthetic streams.

## 1. Quantifiers in Theorem 18

The same expert rules and source work across the whole interval of decoder ceilings. Condition on the public past and any private seed independent of the input. With biased first-block bits the learner has expected fee \(q E a_i\) on issue i. Since the sum of actual fees is bounded even at the last pending reservation, expected first-block gain is at most \(pn\), with \(p=\sqrt6-2\). This remains true when the learner observes all current advice and weights. If the current bit is leaked, the conditional calculation fails.

An independent way to obtain the boundary estimate uses increments of \(2hc-c^2\). Projecting a tentative balance above h onto h can only increase this quantity. Correcting a negative tentative balance \(-R_i\) to zero increases it by \(2hR_i+R_i^2\). The mean contribution of the uncorrected increment is \(-(\sqrt6-1)\) since the shock has mean zero and that variance. Starting from zero and using the upper bound \(h^2\) gives \(2h E\sum R_i\le h^2+n(\sqrt6-1)\). The fifth expert's gain expectation is \(p(n-E\sum R_i)\). No conditioning on the final winning index is needed.

The comparison in the wait uses \(G+L\ge H-1\), where H is the mixture of gains **before** null mixing. The tail maximum is attained by a first-five column on all-one tail outcomes. The biased prior gives a lower bound \(0.075(1-\lambda)n-12\sqrt n\) since \(5-2\sqrt6>0.1\), \(1-\rho/4\ge3/4\), \(7/\sqrt n\le7/\sqrt3\), \(6\sqrt{\log(6)/2}<6\) and \(pC<\sqrt n\). The fair prior gives at least \(\sqrt n/4\) from \(r\ge n/9\) and \(E|W_r|\ge\sqrt{r/3}\). Mixing the biased prior with probability 1/64 gives a **single law**, independent of both decoder and ceiling, with expected regret at least
\[
 \sqrt n/20+(1-\lambda)n/1000 .
\]
The supremum over streams is at least this average for each decoder. A universal deterministic witness would fail at \(\lambda=1\). On any fixed proposed witness, one admissible policy always follows that witness's winning column, which is feasible on every stream. This refutes the stronger reversed quantifiers. The upper proof needs exogenous advice because the unmodified virtual ledger must be replayable.

attack.py tests the six internal strategies via multiplicative updates at 48 decimal digits. It checks 1,320 exhaustive histories at n in {3,5,8,10} and 24 longer cases, including all-good paths. Eleven waits are nonempty. There are 6,720 ceiling comparisons, 4,929 positive reflected shocks and exact binomial checks of the fair lower bound for 200 walk lengths. This finite check is secondary to the proof.

## 2. Lemma 7

The anchor at i has zero derivative. An interval ending just after i still needs the transition from i to i+1. The code must save the live set before popping releases. With \(f_a(x)=x^2/(|x|+a)\), the derivative is \(x(|x|+2a)/(|x|+a)^2\). On one side of zero the reciprocal identity \(f_a(x)=|x|-a+a^2/(|x|+a)\) gives the exact same-side remainder. On a crossing integrate the derivative bound \(2/a\) and also use the global slope bound one. This yields the two remainder envelopes in the paper. verify_math.py recomputes them in 8,748 rational coordinate cases.

For a positive increment e, divide by \(\sqrt{v+e}-\sqrt v\) with v the earlier same-parity energy. The normalized factor increases up to \(v=e\) and decreases thereafter. Two parity sums cost at most \(4(1+\sqrt2)\sqrt{2Q}<14\sqrt Q\). An interval whose first crossing is at s has at most two enabled contributions beginning at s, since the energy through s is known by s+2. Each can cost two and terminal distance costs two, yielding 20. Rounding widths upward cannot invalidate the bound. For the uncrossed case the terminal deficit adds \(2/M\) per interval. The constant 20 is sufficient. This audit has no lower bound on the best constant.

## 3. Lemma 9

Set \(b_s=1_{s\le v}\). Direct expansion of \(\sum(b_s-p_s)(U_s-U_{s-1})\) gives \(U_v-p_TU_T+\sum_{s<T}U_s\Delta_s\), including v=0. At a positive discard the coefficient is positive throughout and the selected price is one. The symmetric negative discard forces zero. Hence discards cannot increase the original expression relative to the projected one. Comparing release and issue order loses at most \(m\omega\) for the pending comparator prefix and another \(m\omega\) for predictions missing at T. The remaining released terms are bounded by scalar movement. Censored indices can be included as nonnegative terms.

The rational distance has second derivative at most \(2/a\) and gives the looser scalar remainder \(e/a\). The two parity sums are at most \(2(1+\sqrt2)\sqrt{2Q}<7\sqrt Q\). The one-sided variant in Lemma 11 requires testing zero first. If the algorithm outputs a positive price, the unprojected revealed sum is at least the projected scalar state, which exceeds \(-m\omega\). A lower projection would invalidate this last inference. The delayed prefix comparison itself allows both faces.

The independent rational recursion uses five slots, all 120 admissible truncated calendars and 32 extreme sign sequences per calendar. It checks the local gap, discards, movement and both prefix comparisons for 23,040 prefixes including the empty one. It sees 52 clipping events.

## 4. Theorems 10 and 13

| Obligation | Independent check or derivation | Failure mode |
|---|---|---|
| Score timing | Recompute masked or full cumulative gains directly from the release list, using original absolute differences. | Using unreleased labels would improve the score illegally. |
| Capacity | Rebuild every expert ledger in issue order from the full phase endowment. Original phase-zero experts start empty in the model. | A point refund can be lost to later saturation. Adding it to the final balance can overstate resources. |
| Movement | Recompute interval energies from all adjacent decisions. Compare the entire lagged W and the exact grid gradient against every simplex vertex. | Excluding an index released at the current slot from the preceding transition misses one energy. |
| Small regime | The increase in record plus balance is priced by the clipped quadratic. The movement debit \(3\epsilon h^2/(2B)\) equals c/4 for the rounded small scale. | At h=0 set the slope to zero before division. |
| Middle regime | The product \(B/(B+J-Y)\) is formed from the pre-issue drawdown. Refund defect uses the historical mixture and the new weight only in the analysis. The excess coefficient \(m+\epsilon m(1+2h/B)\le6.5<12\) at the original scale. | Plugging a post-issue price into the optimization can introduce circular dependence. |
| Large regime | On plays, multiply the contracted gain by \(1+mp/2\), use \(\ell+g/2=|g|/2\), then maximize \(\lambda(\epsilon-\lambda)/(2+\lambda)\le\epsilon^2/8\). The last skip pays for the omitted gains. | The masked score must include the flag of the issue, independent of the later release flag. |
| Energy absorption | Beyond the first crossing, a tail of energy U adds at most \(\Gamma\max(1,\sqrt{U/k})\) while the saved term is at least \(\Gamma U/(2k)\). Before the tail at most two increments each cost at most the peak. | Dropping the two-slot lag loses an additive peak term. |
| Stationarity | Exchanging grid mass gives progress at least \(3/(4M\lceil\sqrt s\rceil)\) before stopping. The argument uses convexity of the correction and the gradient gap, without needing global concavity. | Position updates on an unconstrained floating grid can produce a zero move. |
| Bit cost | Common input-product and grid denominators control balances and Y. Powers of current prices do not propagate into future expert accounts. Widths and scalar decisions reset. Cash in GD22 is a sum of distinct action fractions. | A count of arithmetic operations alone gives no bit guarantee. |
| Restart | The active gap is at least \(\sqrt t/4\). Segment curvature \(O(k^2t^{5/2})\) implies accepted step \(\Omega(1/(k^2t^2))\), hence \(O(k^2t^{5/2})\) iterations. | A fixed cap on halving counts could stop before certification. |

There are 720 decisions per implementation across 40 fixed-length streams each, including 200 batch updates across the pair. The reference checks read trajectory values from the implementation under test and recompute ledger quantities, scores, gradient gaps and interval sums. They do not generate all decisions independently. The proof still requires the global inequalities in the manuscript.

restarts.py covers every truncated calendar of sizes 1 to 6 at k in {1,2,4}. For each of 2,619 calls, compute a lower bound L by searching all probability vectors on a denominator-six grid with square roots rounded down. Compute a global upper bound U by using either the unit cap or \((kx/a+a)/2\) per interval, choosing a positive rational a near the uniform-mass square root and maximizing the sum of affine terms at a simplex vertex. In every case \(U\le\widehat\Gamma\le3L\). Of the calls, 1,208 needed at least one step. These independent bounds bracket the true continuous value without using the certificate routine's derivatives. They do not address large horizons exhaustively.

## 5. Braverman et al.

Use the archived [Optimally Pacing Budget Spending and Learning](https://arxiv.org/abs/2610.11074v1), equations (5), (8), (9), (13), Algorithm 3 and Theorem 4.6. See references.csv for the PDF checksum. The resource coordinate is evaluated jointly with the expert weights. For the example in §11.2 and \(h=2\), the two first-order equations are
\[
 w=\sigma((1/6+v/8)/\rho_x),\qquad v=\sigma((w-1/2)/(8\rho_v)).
\]
Here \(\sigma\) is the logistic function. Check the sign of the first equation before doing any numerical solve. The first expert always has weight strictly greater than half. With both regularizers one, the raw prefix charge is 2.05709727 for two credits. Encoded cost through the second issue is 1.00356858, within the horizon budget two. Twelve numerical settings confirm the sign. This is a failure of the specified barycentric conversion. Algorithm 3 satisfies its own constraint.

For the positive result, the reward offset on each stopped round helps transfer regret. The coefficient of the balance in each logit is \(v/(4H\rho_x)\) because the expert prefix discrepancy is negative. The softmax Jacobian times any vector d has components \(w_i(d_i-\langle w,d\rangle)\), giving the required norm bound. Up to the stop, sum \(w_t(c_{t-1}-c_t)\) by parts. The initial term vanishes, the terminal term is nonpositive and the remaining variation is at most \(h\sum\|w_{t+1}-w_t\|_1\). Null rounds thereafter can only decrease excess. Applying the paper's Lemma 11 separately gives the partial rate in §11.2. The choice of regularization uses the horizon. The reduction needs next-round feedback and the extra repair lemma. It does not settle hidden schedules or imply a performance lower bound on other controllers.

## 6. Output precision

The upper and lower threshold neighbors must differ when the real threshold is off-grid. Treating both with the optimistic upper threshold would undercharge in 3,432 of 8,112 rational tests. With threshold \(1/3\), grid step \(1/2\) and action \(1/2\), the true fee is \(1/6\), the optimistic fee zero and the conservative fee \(1/2\).

The lower envelope at the learner and upper envelope at the experts differ by at most a cell. For each issued action, the two signed errors in \(f-\ell^+(a^*)\) oppose one another before positive-part projection. Likewise the two affine branches of the gain differ by at most a cell in the required direction. The small and middle regimes pay one cell on the expert comparator, five on the priced gain and one in the final reduction bound. The large regime pays at most five cells in total. The proof works on the new trajectory. It gives an additive bound relative to the regret proof, not the observed difference of two algorithms on a fixed input.

The lower bound is a covering argument conditional on predetermined finite output sets. An adaptive rule with an advice-dependent codebook could include the exact current advice, so the lower example need not work there. Denominator S does not bound the bit cost of all arithmetic. Cash is an integer multiple of 1/S. The scalar state has denominator dividing M times the denominator of m, since projection thresholds are dyadic plus multiples of m. The internal gradients, interval energies, pending set and restart iterates still have polynomial bounds. No logarithmic-space claim is made.
