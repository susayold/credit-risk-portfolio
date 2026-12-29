# Stage 25 plan before evaluation, 29 December 2026

Parent 4eb6a686f3054c2d49aaac790bccf617b563ebe9. All streams synthetic. No hyperparameter selection after observing results. Preserve negative results and distinguish the guarantee from empirical comparisons.

1. Try to falsify Theorem 19 using boundary cases, switches of the cash gate and incorrect rounding controls. Check original and charged ledgers separately and test the alphabet lower bound's quantifiers.
2. Derive a hidden-release variant using the one-resource entropy coupling of Braverman et al. Test whether unmodified Algorithm 3 or a modification is being used. In particular handle h=sqrt(T).
3. Keep the GD24 expert and outcome grids. Carry a signed, bounded rounding residual in integer units with P the smallest power of two strictly above N. Refine to a midpoint only when the accumulated target is farther than a third of a coarse cell from its nearest coarse point. Compare against GD24, static nearest on S and static nearest on 2S, with the same advice and fee grid. Retain GD22 historical regret as numerical reference only.
4. Run paired update timings on the same GD24 84 inputs with alternating order. For a separate evaluation use T=96, seeds 25000..25015, K=4, epsilon=1/2, h=36. Cross immediate, batch, censored and random 1..16 feedback with favorable, unfavorable, continuous and mixed outcomes. Include a cyclic above-unit expert in the holdout. Compare exact regret versus the original expert advice, safety, bit lengths, cumulative signed errors and adverse cases. Label ablations and separate the two sets.
5. Review the complete manuscript and submission readiness. Do not submit.
