# Technical review, stage 27

The parent is commit 4a32e9d848e0c26d490e8ec5e4ae64a6af16a4b6. The parent manuscript blob is 3d4e10caf1755843ad18f64dbc7ed581b5d91b8c. Compare [stage 26](../26/manuscript.tex) with Sections 11.2 and 13 of [this draft](manuscript.tex). The proofs below concern exact real arithmetic. The tests concern finite numerical trajectories. This is an internal audit.

## 1. Which claim fails?

Proposition 20 uses one **transformed** resource with expert cost $1/2+(A_{e-1}-A_e)/32$, release reward $(G_i+3)/32$ and no issue reward. The mixture maximizes (8) before seeing the current vector, as in [Braverman et al., Algorithm 3](https://arxiv.org/abs/2610.11074v1). The original proposal is then corrected by Lemma 11. Nothing in the proposition gives a small bound when the drift allowance is linear.

| Attack | Outcome |
|---|---|
| Dependence of the synthetic input on the current maximizer | Compute weights from completed events, freeze the price, then observe the vector and form the new account. A fixed input recursively fixes the virtual stream. |
| Circular stability | The first change is at most 6. After a legal prefix, (9), (10) and the increment in the proof of Lemma 4.3 imply movement at most $12/\rho$ using that prefix alone. This implies the next increment bound 13.5. |
| Large or negative transformed excess | Test the potential with resource probability $\epsilon/2$. This cancels the signed term before dropping a nonnegative comparator balance. The traces contain 6,449 negative transformed prefixes across the fixed and doubling tests. |
| Rounds removed by hard stop | A virtual budget equal to the number of active events suffices since cost is at most one. In a partial doubling block use the prefix guarantee. |
| Taking the price after an update | The record calculation evaluates the derivative at the pre-event argument and multiplies the post-event balance. Swapping both to post-event evaluation is not justified. |
| Omitting the movement cost on every hidden schedule | False by Proposition 21, even after the cash conversion and with both experts tied. |

## 2. Explicit obstruction

Take $L\ge2$, $T=4L^2$, $h=2L$, two experts and cap three. After $2L$ zero-advice rounds, repeat $P=2L-1$ positive/negative batch pairs, length L each. Advice is always (0,1) on batches. Outcomes are one on a positive batch and zero on a negative one. All labels in each batch are disclosed immediately before the next batch in issue order. A censored final release is assigned to the proof tail only.

Each expert's comparison balance is full throughout the batches. Even an unresolved unit charge is replenished by the unit income. The transformed costs are identical across experts, so the exact solver plays ordinary exponential weights on the revealed gain difference, with scale $32\sqrt T$. On positive issues its second coordinate is $1/2$ and on negative issues it is $1/2+\delta$, where $\delta=\sigma(1/64)-1/2$. The original cash controller passes this through because all inputs on plays are nonpositive, the zero-price test succeeds inductively and cash never falls below the play threshold after warm-up.

Thus $\mathrm{Reg}=PL\delta$, while direct summation at successive releases gives $D_*=2P(L-1)\delta$. The $2L$ warm-up intervals are singletons and the batches are disjoint groups with a common last slot within each group. For group sizes $n_j$, allocating mass proportional to $n_j^2$ on those slots attains the Cauchy–Schwarz upper bound $\sqrt{\sum_j n_j^2}$. Hence $\mathcal G_1=\sqrt{2L+2PL^2}$. In particular the ratio of regret to T tends to $\delta/2>0$ although the ratio of the information cost to T tends to zero. The small coefficient explains why a corrected implementation can lose on the finite panel. This is a separation for this wrapper and scale choice. It is not an impossibility theorem for every use of pacing.

[Square family](results/square.csv) checks the formula by actual execution for L = 2,4,8. Larger rows evaluate formulas only. [Timed blocks](measurements/runs.csv) separately use warm-up h = L, P = L, T = L + 2L². The same calculation replaces the sigmoid argument by $L/(32\sqrt T)$. No experiments of hundreds of millions of rounds are claimed.

## 3. Two answers to the horizon problem

### Keeping the original optimizer

In epoch, only the virtual instance resets. A block with N events uses $\rho=\sqrt{N/k}$, $N\ge h^2$, initial replay $h\mathbf1$, local $Y=J=0$ and common initial account $a_0=F'(h)h$. Earlier issues released now still earn their reward, with local increment zero. The real ledger remains continuous, including pending reservations, scalar inputs and prices. The cost discrepancy for an expert is $(a_0-A_e)/32$. In the conditional binary logit this gives $(Z-a_0+\langle w,A\rangle)/(16\rho_v)$ where Z is in unscaled units. The common expert offset cancels in the expert softmax. Ignoring the offset in the binary logit gives a different controller.

The terminal comparison adds at most $2h$ for the initial potential and $2\epsilon h$ for the comparator offset per block. These are covered by $\sqrt{Nk}$. The sum of geometric block costs is $O((h+\sqrt T)\sqrt k)$, even if the last block is barely started. Use one global issue-to-release drift sum. Each crossing pair costs at most two, and on next-round feedback there is at most one split pair per boundary. With arbitrary delays the term remains. This version answers the horizon question alone.

### Correcting drift for arbitrary schedules

In anchor the virtual cost is $1/2+d_e/8$. There is one resource, with expert deviation $-C/8$ and mixture deviation $Y/8$. The objective uses the record-shifted binary conjugate, a shifted simplex entropy, growing scale and interval terms. The fixed-horizon hard stop has been replaced by the actual safety layer. This is a different controller. The proof needs the following details.

1. If issue i occurs at event $a_i$ and its release at $c_i$, use the inclusive interval $[a_i,c_i]$. The anchor set is known before this event even without knowing which item arrives. Event mass pushed to the most recent issue only enlarges interval mass. Lifting issue mass to its issue events preserves every mass exactly. This proves equality for the clipped complexity at every K, including censoring.
2. Lag matters. At event s compute the gradient using energies only through $s-2$. After solving update each interval containing $s-1$, including an item just released at $s-1$. The implementation retains that departed anchor one step. The last transition to the best vertex is analytical only.
3. Summing pre-event cumulative gain times the next weight change pairs a gain with $w_{c_i+1}$. Write $D^+$ for the resulting distance sum. The fee term instead uses $w_{c_i}$. The discrepancy is bounded by total adjacent movement V since each release has its own event. Gain and fee coefficients together are at most $m(1+\epsilon)\le6$. This sets the coefficient of the anchor gradients.
4. Centering a balance vector gives $|\langle C,\Delta\rangle|\le h\sqrt{e_s}$. The binary potential has curvature at most $1/(2B)$, so the charge is at most $h^2e_s/(4B)$. Pricing with the pre-event balance costs at most $6V$. The fee conversion contributes up to another $3V$. Young's inequality absorbs $9V$ using the growing square-root scale. The factor 162 in the paper follows from $9\|\Delta_s\|_1\le18\sqrt{e_s}$.
5. Lemma 7 converts $D^+$ into a signed sum, $20W_E$ and $4\sqrt E$. The signed sum enters the gap test. The crossing calculation covers the remaining W by the negative shifted-entropy remainder. It never asserts a small absolute movement sum. No schedule is needed by the policy. At large h the rate $O(\mathcal G_k+\epsilon h\sqrt k)$ may be weaker than Theorem 10.
6. The proof uses a first-order gap, not global maximization. In the code a vertex step of size $\min(1,g/(2K\theta))$ has increase at least $\eta(g-K\theta\eta)$ from the entropy Hessian and convexity of the other terms. A coordinate exchange is accepted only with at least this certified lower bound. The iteration safeguard is an implementation limit. No finite-precision regret theorem is inferred.

## 4. Test coverage and boundaries

The independent recomputation uses the emitted weights and raw inputs, so it can detect inconsistency in the ledger, virtual cost equation, price timing, enabled set and cumulative energies. It is not an independent implementation of all proofs. The 2,420 trajectories include all 24 censored schedules and all 16 binary outcome strings on two small advice arrays per event policy, seeded fractional tests for several caps, capacities and expert counts, and prefix comparisons. The extra checks count 20,708 events and 2,059 cross-epoch releases. The largest independently recomputed conditional KL residual was about 2.78e-16. The scaled first-order gap stayed below 0.800001. Neither quantity is a confidence level.

No new data sets, clinical or financial decisions, or external peer reviews are represented. Background comparisons are scoped to [known temporal graphs](https://proceedings.mlr.press/v247/gatmiry24b.html), [delayed OCO reductions](https://arxiv.org/abs/2602.02634v2) and the cited pacing preprint. The 22 references and source PDF hashes are in references.csv.
