# GD22 proof audit

Original line ranges refer to the frozen GD21 TeX file. Candidate replacements are in GD22 §§8.3, 9 and 11. The analysis is internal, AI-assisted, and based on exogenous streams. No formal proof checker or independent human reviewer has endorsed it.

## 1. Interval correction (GD21 lines 360–409)

Write a for the positive coordinate width, u and v for the distances from the old anchor, and d for the one-step distance. The derivative of the smoothed absolute distance on a positive displacement x is 1−a²/(a+x)². On the same side the exact remainder is a²d²/((a+u)²(a+v)). In the comparison with 2d²/(2a+u+v), the denominator-cleared slack is 3a²u+a²v+4auv+2au²+2u²v. Across the anchor d=u+v. Taking the smaller of d²/a and 2d gives at most 4d²/(2a+d), splitting at d=2a. Thus vanishing simplex coordinates or large jumps through the anchor do not defeat the bound.

The one-slot lag excludes the most recent transition but includes every preceding transition of the same parity. For a parity group the ratio to the increment in square-root energy is bounded by 4(1+√2). Combining two groups costs at most 4√2(1+√2)<14. Before saturation, endpoint smoothing adds at most 2√Q+2/√i. At saturation one pays 14 for the partial telescope, at most four for two remaining enabled gradients and two for the terminal distance. A release at s must still be charged in the movement from s−1 to s.

**Negative control.** Take n=10,000, T=2n. Use a constant first vertex for n steps and then n equal moves to the second vertex, all labels censored. Every movement energy is at most 2/n², so W≤2n√(2/n). The first n anchors alone have total distance 2n. Deleting the linear term would bound this by 40n√(2/n)+4√(2n)<6,223. The full lemma retains that term.

**Coverage.** 192 arbitrary paths, 1,976 saturated intervals, 1,096 unsaturated intervals, 44,269 coordinate tests. Decimal diagnostics check local components. The first-crossing proof is analytic. After the first crossing at most two increments of size at most peak overlap enter before the lagged negative term is active. Normalizing remaining energy gives a term at most Γ max(1,√(U/k)), absorbed against ΓU/(2k) up to constants.

## 2. Delayed scalar prefix (GD21 lines 485–544, 575–606)

At an upper discard, the minimum coefficient over [0,1] is at least D'−mω−θ=2. The endpoint rule picks one exactly. A lower discard chooses zero. In both cases the discarded increment times comparator minus action is nonpositive. This argument needs the endpoint test. An arbitrary point merely satisfying a positive tolerance need not have zero residual against an unbounded discarded increment.

For each prefix v, summation by parts leaves U'_v−p_T U'_T plus the linear movement term. Symmetric truncation bounds both endpoints. With only upper truncation, a positive terminal price requires U'_T≥−mω by the failed zero test. Translating the comparator costs at most mω because the unrevealed issues from a prefix all cover its last slot. The learner loses at most mω for censored observations and pays m times endpoint movement for all the others. The final scalar transition has zero movement. In contrast the simplex calculation uses a terminal comparator vertex.

**Negative control.** After 300 immediate inputs −1 and twelve +2 the true cumulative input is −276. At decision 313 symmetric truncation permits a positive price. The one-sided update gives zero. This breaks the stronger cash inference if the lower face is kept. It does not refute Lemma 9.

**Coverage.** Both truncations, 954 streams, 6,262 action-gap checks, 349 negative and 120 positive discards, 7,216 prefix tests. Every binary sign pattern and truncated schedule through four is included, followed by longer adversarial and random cases. These are finite checks of explicit inequalities before absorbing energy, not a numerical estimate of an asymptotic constant.

## 3. Constructive joint rate (GD21 lines 565–699)

The original potential at fixed record is exp((Y−J)/B)(B+z). Replacing z by z−d leads to second derivative exp((Y+d−J)/B)(z−d−B)/B². It is nonpositive on the stipulated interval. A defect is charged only at a refund with d≤0. During a record reset at the actual new balance, the derivative in J is nonpositive. The issue increment is computed with the original weight. The proof moves to the next weight before each next batch for analysis alone. The difference between displayed weight and stored issue weight must be paid explicitly. Dropping it is unjustified even if the experts are individually feasible.

The legacy small-capacity calculation was checked with the old weights on 48 positive-capacity streams. The exponential calculation and new reciprocal calculation used the same event histories, including arbitrary vertex jumps, for 1,866 middle-regime events each. This is a comparison of inequalities on the given trajectories. The new policy is allowed to take different actions. No speed comparison is inferred.

**Batch control.** For the full-endowment subproblem take N=32, m=3, K=4, h=24 and B=336. Reserve 3 twelve times followed by 1. Release all thirteen together in order with outcomes 3. At the last issue the pre-issue balance is zero. Just before its refund the balance is 24, Y=−12, J=24. Its price changes by 3136/29791. A substitute using only a one-slot gap allows 9/336=3/112 and fails. The actual count Q=14 includes the batch, giving 3/8. This example targets a fixed-phase argument with initial endowment 24. It is not a zero-initial-balance stream without a saving prefix.

**Joint certificate.** Using the weights of the new policy, historical policy and alternating vertices, events.py checks the pre-cash comparison on 216 paths. Let L denote cumulative weighted expert gain minus proposal gain, P the largest positive prefix excess of proposal fees, A the sum of l_s times balance movement, and R the sum of refund defects. With E total weight energy, the small-regime check is

    L + εP ≤ ε(h + B/2 + R + A + 3h²E/(2B)).

In the middle regime let U be the sum of the explicit m-weighted price-pair bounds plus m per censored issue. Let V be 6/B times the sum of absolute balance movements at weight changes. The check is

    L + εP ≤ ε(B + h + R + U + A + V) + ε² h N/B.

This verifies the part where fee and gain terms must cancel on the same path. The separate scalar conversion and interval-energy absorption are still needed to conclude the rate.

## 4. Attempted joint reduction and replacement proof

[Braverman et al.](https://arxiv.org/abs/2610.11074v1), §4, equations (5), (8) and (13), combine expert regret with price times the difference between algorithm and comparator expenditures. [Ryabchenko, Attias and Roy](https://arxiv.org/abs/2602.02634v2), equation (3), Algorithm 1 and Theorem 5.2, charge movement in observation order. Their wrapper uses observation-time updates. A raw composition that also reorders cash fails on a path saving h units then spending two h times and seeing those h fees first. The observation-order deficit is h even though the issue-order ledger is feasible. This does not prevent a transformation that prices the two clocks separately.

In GD22, issue and refund updates are priced as separate events. The small-regime energy term comes from maximizing r(Y−J+z)−B(1−r)²/2 over r in [0,1]. Its slope saturates at a record crossing. The charge for discarded income makes Y+z invariant across an issue at fixed weights. Therefore the lag error depends on the previous weight change alone. At h=0 use the individual unit bound directly. A single application of the published terminal guarantee does not supply the running record.

In the middle regime put ξ=1+(J−Y)/B. The rational potential at fixed record has derivative 2(z−d)/(B(ξ−d/B)³) in the event increment d. Its second derivative has the sign of −ξ+3z/B−2d/B, at most −1+1/4+1/2. Its change in J is nonpositive on the crossed portion. This eliminates the Taylor approximation of an exponential from the earlier bit proof. Post-issue weight price differs by at most 6/B. The joint comparison uses the same realized weight on the gain, fee and shrinkage sides. The solver needs only pre-issue data and known advice. The price, once evaluated, is fixed during the simplex solve.

The two cited results motivate components of this proof. The additional identities, delayed matching and decision-time gate preclude describing it as a direct invocation of those theorems. No universal impossibility of a different reduction is asserted.

## 5. Proposition 17, new in GD22

The new quantifiers are one specified admissible source and five expert policies, then every feasible zero-preserving decoder, then some exogenous stream. Four comparator columns play one throughout the tail. The fourth and fifth both play zero in the first block, but only the fifth stays at zero. Keeping that distinction is essential so the first-block best G is nonnegative and an expert attaining it can earn the entire tail. The fifth action earns encoded reward one half, unlike the null action at zero reward. A policy may wait L rounds on the fifth expert and still meet the original encoded bound. The overperformance H−G is computed before null scaling, whose entire effect is separately charged by T(1−ρ).

For the lower bound, the decoder may increase nonzero proposals and see the current weights, but cannot use the current random first-block outcome. It must output zero in the wait. The term G+L≥H−1 restores the first-block gain comparison against a feasible expert. A decoder permitted to override zeros has an escape. The 32-run diagnostic deliberately tests it. The positive theorem on joint learning is consistent with the negative result, since it uses its own controlled source and analysis.

At n=10,000 use √6<2.44949, log 5<1.61 and √8050<89.73. Hence the lower bound exceeds 1010.2−7−538.38=464.82. The script certifies these inequalities using integers and fractions. The small-tree check is numerical and does not certify all real streams. The additional separation is an internal result awaiting review, not an established priority claim.
