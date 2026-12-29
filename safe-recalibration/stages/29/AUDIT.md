# Stage 29 internal proof audit

All line references use the frozen [GD28 LaTeX](https://github.com/susayold/credit-risk-portfolio/blob/6329d1a18089d43202c3f518657c0a1de535c7dd/safe-recalibration/stages/28/manuscript.tex). The line map assigns each nonblank source line to a mathematical step. Consecutive lines in a display share a rationale. A line hash verifies scope only. The review assumes the auxiliary results cited in each step except where checked below. This is an internal audit, with no external referee or formal proof assistant.

The main manuscript retains Theorems 2 and 10 and renumbers Theorem 23 as 17. No counterexample to those statements was identified within this scope. The main risks remain the interval correction of Lemma 7, the scalar comparison of Lemma 9 and their rational implementations. See also [the prior analysis](../28/AUDIT.md).

## Theorem 2

**L104-108** Compare each term at h=T with the first for ε≤1 and k,T≥1. Monotonicity justifies the cap. At ε=0 all three vanish.

**L110-116** Upper quantifiers require one deterministic rule on the whole stream class. The lower adversary may fix a law separately for each schedule. Averaging gives a stream for each randomized learner. A lower bound on the easier true-harm learner game transfers to the reserved game.

**L117-118** At k=1 the middle interval is empty. The example gives exponents 3/4, 5/8, 11/16 for the three terms and 1/2 for information. No strict intermediate branch is needed here.

**L120-121** Full expert endowment is a strengthening for the upper proof only. Tie-breaking makes J single-valued. Include non-arrivals as observed history. Terminal disclosure is analytical. The finite prior is not a new distributional assumption on input streams.

**L123-130** Rescale bounded v after centering. The maximum includes the empty prefix. Γ₁≤Γₖ. Reveals at the terminal slot cover right censoring.

**L131-133** A previously revealed synthetic vector is measurable now. Predictable bets thus integrate to zero. Conditional expectation of the sign vector evaluated at J uses posterior at release. Subtract the same calculation at issue. Their difference is the expected L1 distance, with no independence of delays required. The manuscript now displays the identity. Section 5 and Lemma 9 use no posterior result.

**L135-141** Deleting a predictably negative-gain action reduces both the fee and the reservation on every replay. Keep the original winner. Replace the release posterior for the original gain before deleting. Since g+2ℓ=|g|≤m, the retained conditional gain lies in [0,m−2c]. Thus c≤1+ε/2.

**L143-147** The cash test uses only old released fees and current reservations. The played record includes zero. A positive increase is at most c−1, so the shrink fraction is well defined in [0,1] even at c=0 by convention.

**L148-149** Omitting each skip adds at most one to any record. When shrinkage occurs, c>1 implies b′≤ε, giving loss at most εd′. Jensen and ℓ(0)=0 bound the conditional charge by Pc−d′. Summing subtracts the running maximum.

**L150-153** There are v−N earlier plays at the last skip. Pending fees add at most mω. Bound centered deviations by their pathwise maximum before expectation. Last skip need not be a stopping time. The term εN is absorbed by O(G). Clarified.

**L155-159** Old replay increases by at most the sum of new refunds because the cap is monotone and 1-Lipschitz in each charge. Inserting u costs at least u−1. Subtract the current refund to obtain the vector inequality.

**L160-165** Pair each released refund with its original subtraction. Unpaired subtractions are nonpositive. Abel summation leaves h+Mₙ−⟨pₙ₊₁,Cₙ⟩. Use centered negative fees to bound conditional minus realized totals. The new exact tests retain the terminal product.

**L166-170** Cᵢ is known at issue. Cross terms vanish by conditioning on the later pre-issue history. Use KL(pᵢ₊₁ ∥ pᵢ), whose expected sum is at most log K. The reverse direction can be infinite. Doob and k≥1 absorb h.

**L172-177** True fees are dominated by reserved charges. The true balance lies in [0,h]. Its overflow is in [0,1] because income is one. The identity holds even if J depends on unreleased outcomes.

**L178-183** Use conditional expectation at rᵢ for the fee of J. Project the true balance rather than treating it as observed. D′ᵢ=Eᵢ₊₁Bᵢ−EᵢBᵢ is adapted and conditionally centered. The raw residual can fail adaptedness. Clarified in text.

**L185-189** The indicator of including increment i depends on cumulative expected overflow through i−1. Stop at zero for ε=0. Overshoot is at most one. The new display retains the negative overflow up to the stop, enough to pay for all future positive drift after a crossing.

**L190-196** Expand the stopped square with β predictable. The mixed term has zero expectation. Use Z₁=h, terminal Z≤h, β≤ε/2+|e′|+a′ and drop −β². Absorb the overshoot via G≥1.

**L197-198** Doob gives a root of h times (εT+G). Bound √(hG) by (h+G)/2. If h>εT use the deterministic εT/2 bound on S*. Multiplication by ε produces the three scales with the information term absorbed.

**L200-201** Observable histories share action coordinates. A first off-support continuation can play zero because earlier charges cannot increase. On the common compact convex feasible set, regret with each stream's own rate subtracted is convex and continuous. Finite minimax then the finite intersection property yields deterministic existence. No complexity or global measurability claim follows from this step.

**L203-206** Each current interval ends at the last observed slot or is truncated through today. No forecast of d is used. A current uniform mass is feasible, so the oracle length set contains t. The radius is ≥1 and L≤R².

**L207-207** Even after later refunds an earlier prefix can pass at most h into this phase. Replay is monotone. Pad after the evaluated phase only, so no actual decision sees synthetic data. Restrict and renormalize slot mass to bound the real part by R, then bound singleton padding by R. Old learner charges cannot increase. Geometric summation across distinct occupied levels proves simultaneity.


## Inherited lower and large-budget arguments

**L403-407** Split atoms at bin endpoints. Any segment meeting three positive-length bins contains a full one. Earlier released signs involve disjoint earlier slots, so even known schedule information gives no bias about the current sign.

**L408-414** All 2^k binary columns fit and can reserve one each round. The bin sign chooses an existing column in hindsight. Gaussian sign correlation yields the arcsine bound even for zero intersection by independent randomization.

**L420-425** Use η=ε/8 in the local regime. A midpoint step is stopped using earlier prices. Its overshoot is at most η/4. D≤m follows from 5η+3η²≤8η. Conditional fees equal p times the action and gains equal r times these fees in expectation.

**L426-431** The true-harm surplus is nonnegative pathwise even for the relaxed learner. In the enlarged past filtration a fresh midpoint coin is centered. The terminal Abel term has favorable sign. Advice contains no future price coin.

**L432-435** Public columns prescribe both spending patterns for each window. The maximizer can select a pattern after seeing prices. Private restart at zero is conservative. The old no-overflow assertion uses the old shorter window only. The local proof replaces it.

**L436-445** The maximal inequality gives probability at most 1/4 of an early stop. The surviving fair step gives the factor 3/8. Use a maximum over clips, not optional stopping at a last clip. A peak slot per window with mass 1/n covers every counted interval since n≤k.

**L450-457** Only the lower side and the large-budget policy are inherited from Theorem 8. Its general upper envelope alone does not prove Theorem 2. Use ε=0 by the information result.

**L506-512** The play bit is known before acting. Zero masked gradients still occupy their original indexed slots. The shrink factor is in [0,1]. Concavity with zero baseline gives the comparison on play.

**L513-521** Use |g(a)|≤2m/(2+λ) and λ(ε−λ)/(2+λ)≤ε²/8, separating a negative numerator if needed. Last-skip counting and the scalar bound repay omitted gains. Large capacity needs no numeric upper bound on h.

**L523-526** For ε>0 use the longer windows. If the floor vanishes, T<2 or b<ε and the extra rate is covered by Γ using the first or second term respectively. Savings stay in [0,ηL₀]. The zero endpoint uses the information witness.

**L527-533** Fix the price path before selecting planned actions. The coins remain conditionally independent. The centered innovation is planned minus realized planned spending. R≥0 restores clipped harm. The cap applies to the true ledger before subtracting planned savings.

**L534-538** If R>0 the reserved balance is zero, so true balance is ≤mωⱼ≤A/2. Under A≤h−ηL₀ no overflow occurs there. Adding R then lowers squared distance by at least AR. Elsewhere an upper projection above A can only help. The cross term vanishes conditionally on earlier coins.

**L539-541** Start the squared potential at A². The bound on total expected R follows by summation. On large-A windows specify zero advice in advance using the fixed schedule, which does not reveal future price steps. Account for omitted planned gain in O(A). Apply peak placement, floor comparisons and the maximum of the two lower witnesses to absorb the subtraction.


## Theorem 10

**L543-550** The theorem is in the real-arithmetic model. Theorem 13 handles bits. Γ=N for k>N, so zero play suffices there. At ε=0 the gated strategy works. For h≥εN the first branch wins. Else a single full expert ledger spans the oracle.

**L552-559** Lemma 11 accepts predictable proposals. The maximum is on true proposal harm, including the empty prefix. The implementation sees only indexed releases.

**L560-565** Test zero first. A positive price entails U′≥−mω. Only upper truncation occurs, so raw revealed input dominates the state. Restoring missing inputs costs another mω. The Abel endpoint is at most D′+mω≤2D′ even with an unbounded negative state. At the upper discard the endpoint is one.

**L567-571** The test has room for the entire action and a skip costs zero. The signed inputs stay in the scalar domain. Price and action precede the outcome. The factor four matters at m=3.

**L572-576** At the last skip the prefix sum of y is at least L−O(Γ). Multiply the scalar inequality by four. For nonnegative gain at a, the Lipschitz loss is at most μ and the fee at a is zero.

**L577-583** If gain is negative, u−a=μ, fee increases by μ and gain decreases by μ. Hence left side is μ(ℓ(a)−2)≤εμ. At the last positive play use the pre-issue bound minus at most one more. Removing skips costs at most L. Combine m+ε≤4 with the price rebate.

**L585-593** Cₛ depends on advice, with a full new reservation. Both possible lₛ are known before solving. The best vertex is appended only for analysis. The gap test is first order, not global optimization of a convex maximization.

**L594-601** Apply Lemma 7 to 12D and the shifted entropy remainder −θe/2. The quarter-energy term leaves slack. The constant ck is of order U in the small branch. Retain the negative W term for the crossing argument. Gain comparison uses concavity and the release clock.

**L603-608** Processing fees in observation order can violate the original prefix constraints. Refund Y at original issue weights. Compute C⁻ and C before solving. At every prefix the unresolved charges dominate true fees, so J covers proposal excess. The bookkeeping weight change uses no future input for actual execution.

**L609-614** At current weights a replay refund increases z by at most its current weighted face value. Difference from the original weighted refund is ≤m times the L1 weight distance. Each refund is processed once. Issue defects vanish for both increments.

**L616-622** When h=0 each proposal is at most one. Otherwise B=h√k. Clipped derivative, unit slope on a record crossing and 1/B smoothness yield initial h and final lower bound J−B/2. A refund defect is multiplied by at most one.

**L623-629** C₁⁻ is constant. Lag in l costs h²√(eₛ₋₁eₛ)/B, and the direct remainder costs h²eₛ/(2B). Young's inequality gives 3h²/(2B). Multiplication by ε gives c/4. The drift coefficient m(1+ε) fits within 12.

**L631-638** The middle range implies B≥12 max(1,h). Thus α≤1/6, and the proposal is a contraction. l uses the pre-issue drawdown, while α uses the just solved vector. The latter is absent from the solve.

**L639-643** For |d|≤3 the denominator is positive. At a refund ξ−d/B≥1, so a defect has coefficient at most one. The second derivative numerator inside parentheses is ≤−1+3/12+6/12. Along a record crossing use the actual nonnegative balance for the derivative in J.

**L644-649** After clearing denominators the tangent remainder is −d²(a²−3az+2dz)/(Bξ³(a−d)²). Since z≤B/12, a≥B and |d|≤B/4 the factor in parentheses is positive. Verified with both signs and d=0.

**L651-657** Slot charges include earlier arrivals in a simultaneous batch. Variation of z and ξ gives 6+36h/B≤9. Cap the variation by price range. Normalize the full slot counts, including the fictitious terminal releases, by their mass 2N and apply the definition of Γ₁.

**L658-664** Pair αᵢ(uᵢ−1) with the refund at its original weights priced by the later multiplier. Each unmatched refund costs ≤m. Include the replay defect. The Q term is absorbed because ε√(hN)/B≤1/12. The post-issue multiplier differs by at most 6/B.

**L665-669** Apply Young with coefficient √(N/k)/4. The leftover 36ε²h²N/(B²√(N/k)) is at most a constant times √(kN) using B²≥144εhN and h<εN. Final Φ dominates J.

**L670-676** Use g/2+ℓ=|g|/2 on each expert and then average. Sum ε²α/2≤ε²h/B per step. If B=12 due to the floor, εB≤12Γ. Otherwise εB equals twelve times the middle term. Drift coefficient is at most 3+3(1+1/6)<12.

**L678-683** Return t when t≤k. Smoothing amount 1/(16t) keeps derivatives finite at zero mass. The calculation uses only the truncated schedule.

**L684-685** The displayed second derivative is negative. Smoothing contributes at most √t/4. A concave tangent and the gap give an upper certificate. Γ≥√t gives the factor three. On a simplex segment the second derivative magnitude is O(tk²δ^−3/2), proving inverse polynomial progress until termination.

**L686-686** Take a running maximum of the estimates jointly with U(t), before the action. The radius is O(t) and oracle length ≤R². A full expert restart dominates earlier history even after refunds, exactly as for Theorem 2. No bit conclusion is drawn here.


## Theorem 23

**L1039-1042** Domain h>0 excludes division by zero. The event rate can exceed the joint rate. Its polynomial total cost and per-anchor change bound are different claims.

**L1043-1047** Changing B before an event cannot increase the primitive at fixed input. Center the balance in [0,bₛ]. Taylor costs bₛeₛ/(2u), paid by the additional scale after multiplication by ε. The terminal shortfall is ≤u min(h,T). The original scalar clock remains separate.

**L1049-1049** Round each energy upward once. Tail error ≤1/(5a⁵) implies summable root errors. Include archived widths and the 1/a seed. Apply the parity bound up to rounded saturation. Use true energies for the negative crossing term. Scalar ceiling costs O(1). Only for k≤T must O(k) be absorbed.

**L1051-1051** The inverse derivative is piecewise affine. Total mass reaches one before any coordinate could exceed one. Ties do not change the interpolated point. Rounding stays on its positive support. The largest-residue rule and the donor exchange give the explicit improvement proved below.

**L1053-1054** Keep only dyadic decisions and rounded energies between solves. Width doubling is strict and saturation inclusive. Rebuilding transient exact rational gradients avoids recurrent denominator multiplication. The heap does not bound the number of groups per gradient.

## Attempts to falsify the rational event claim

The inverse-mass solve maximizes the tangent lower model, with the original negative separable regularizer intact. It need not globally maximize the nonconcave objective. The formula for the inverse applies only on the part of the curve visited before total mass one. All active derivatives agree at the continuous solution. Coordinates at zero have zero rounding residue. The deficit after flooring is an integer strictly smaller than the number of positive fractional residues if that number is positive. Allocating to the largest residues therefore changes only the positive support. The linear Taylor term cancels and the second-order loss is bounded by $\theta K^2/(2M^2)$.

If the weighted first-order gap exceeds $\tau$, the lowest gradient on the positive support is below the highest gradient by more than $\tau$. The old point belongs to the new nested grid. It can transfer $1/M$ between these coordinates. With curvature at most $K\theta$, the model improvement after the exact solve and rounding is at least

$$
\frac{\tau}{M}-\frac{\theta(K+K^2/2)}{M^2}\ge\frac{\tau}{2M}.
$$

Indeed $K+K^2/2\le K^2$ for $K\ge2$, $\theta\le4(s+1)$, and $M>256K^2(s+1)^2$. The exact objective touches the lower model at the old point and dominates it elsewhere. For each event the range bound gives at most $O(M(s+1)^{3/2}\log(2K))$ improving sweeps. This is a worst-case polynomial, potentially large in practice.

**Control that fails.** For the isolated model set $K=2$, $w=(1/2,1/2)$, $\theta=1$ and linear scores $(0,1/16)$. Both regularizer derivatives at w are one. The weighted gap is $1/32>1/64$. The exact mass pair is $(23/48,25/48)$, which rounds to w at M=2. This breaks a constant coarse-mesh variant. M=2 is outside the theorem. At a width threshold with start 8 and accumulated q=1/8 the root is exactly 1/2. An inclusive doubling trigger would overshoot. For saturation q=1 the anchor must be disabled immediately.

**Storage.** Live widths, grids and rounded energies are dyadic. A sum of nested dyadics shares its largest denominator. Products of all input denominators have length bounded by their summed bit lengths. Selected balances, gains and records need only that common denominator times a dyadic factor. Within a solve, a knot interpolation introduces one additional slope denominator. Discarding it after rounding prevents a multiplicative recurrence. This also explains why testing inputs with h near zero and huge h probes a different issue from the number of iterations. The event complexity statement assumes h positive. The main policy separately handles h zero.

## Test interpretation

The finite experiment has 36 laws with 64 equally weighted binary sign paths each. The three experts start full and play a bounded maximum, one, or alternating zero and maximum. They recompute their cap before each issue. The sign is independent of the past but one delay mechanism depends on the current sign. Histories include indexed arrivals, with advice and cap determined by them. These fixtures isolate the projection step. They do not cover arbitrary dependent priors or the minimax interchange. There were 127 law/round combinations with a raw residual varying within a next-history atom. Conditional centering alone would therefore be inadequate. The exact stopped second moment identity held for all 36 laws. There were 160 positive forecast maxima and 1,180 interior stops, counted separately.

The KKT check independently brackets the mass root and integrates the piecewise derivative. It tests the rounded output against the exact continuous optimum and the loss bound on 693 inputs. Only 679 exceed the gap threshold, and all 679 pass the progress bound. The score-translation test uses an offset with numerator $2^{513}+1$. The three full policy variants share code. Agreement on 378 decisions with extreme rational inputs tests implementation consistency. It does not establish asymptotic complexity or amount to three independent proofs. All counts and the precise loops are in [checks.py](checks.py) and [the recorded results](results/checks.json).
