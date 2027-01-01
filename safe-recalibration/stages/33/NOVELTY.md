# Joint reduction attempt · 1 January 2027

## Target and scope

For each hidden schedule, obtain the full regret order Γₖ+U with a single causal strategy, exact charged-prefix safety and a comparator with capped replay. A known-schedule upper bound, a bound for one budget regime or a batch counterexample for one controller addresses only part of this claim. The checks below use the three archived papers listed with SHA-256 in sources.csv. Their PDFs are already in Thu_vien_GD29.zip. I checked the relevant theorem passages again, not an exhaustive new literature survey.

## Strongest composition attempted

1. **Information.** Allow the reduction the benefit of oracle deletion on a fully known graph as in Section 2 of the manuscript. [Gatmiry and Schneider](https://proceedings.mlr.press/v247/gatmiry24b.html), dual program (7) and Theorem 15, supply an information scale on the transitive graph. Threshold deletion pays at most twice the clipped scale in the unconstrained upper calculation. This grants more schedule information than our learner has.
2. **Pricing.** Use the one-resource specialization of [Braverman et al.](https://arxiv.org/abs/2610.11074), Assumption 2.1, Algorithm 3, Theorems 4.6 and 5.5. Direct gain versus harm can incur a linear residual at x=z=1. To avoid an artificially weak test, grant the event encoding of Proposition 14. It telescopes an expert's resource discrepancy and retains the exact positive result at h=√T and prompt feedback. The charge must still be made at issue and an eventual refund uses the original weights.
3. **Delayed comparison.** [Ryabchenko, Attias and Roy](https://arxiv.org/abs/2602.02634), equation (3) and Theorem 5.2, motivate paying drift in addition to base regret. Their formulation charges a distance to an indexed earlier prediction on the observation clock. Our proof also needs a prefix cash conversion on the issue clock. Reordering outcomes alone cannot guarantee this. Saving once and then charging two is feasible at unit capacity. Reversing the same charges fails at the first issue.

The concrete attempted shortcut is to upper-bound each retained endpoint distance by the sum of intermediate changes, charge one unit per deletion, and control the resulting regret plus variation with a common mixture. This allows a direct analysis using a path-length bound on the controller. It fails even in the information-only regime. If instead the graph policy and pricing policy use separate predictions, a coupling error is needed. For two experts at 0 and 1, changing the weight by δ changes the prediction by δ and may change the gain by |δ|. Dropping that term is unjustified.

## What Proposition 18 rules out

Write q_t for the number of retained intervals crossing the movement from t to t+1. On two expert bits, using the triangle inequality inside the drift sum charges at least the quantity Σq_t |a_(t+1)−a_t| for the common mixture, up to normalization. The new proposition shows that on one schedule no fixed schedule-only deletion S and causal sequence can uniformly guarantee

    Regret on all rounds + |S| + Σq_t |a_(t+1)−a_t| = O(Γ₁).

There are n groups, each with 2n long issues and n² singletons. The schedule has Γ₁ ≤ 3n^(3/2). With fewer than n²/2 deletions, at least n/2 groups have at least n retained long intervals. In those groups signs persist for n prompt rounds. A learner's adaptive gain within a block can be charged to the path variation times n. The hindsight binary expert earns at least n²/√24 in expectation. All remaining signs are independent and fair. Averaging gives a fixed stream for each learner. With more deletions, the all-zero outcome suffices. This is an Ω(√n) separation for this particular certificate. The pathwise proof concerns the penalty, not the actual regret in isolation.

The exact tests enumerate 167,980 profiles of deleted long intervals for n=2 through 5, and 36 one-block sign and initial-bit cases for lengths 2 through 10. They verify the counting and single-block estimates, not the complete proposition. The manuscript supplies the general proof. The argument uses a familiar constant-sign block device. No claim of priority is made for that device.

## Limits and remaining challenge

The original delayed OCO theorem has an endpoint penalty. An outward step followed by a return can have zero endpoint distance and positive path length. Proposition 18 therefore does not disprove that theorem or rule out endpoint-sensitive wrappers, adaptive deletion, charging losses only on retained rounds, or other decoders. The fixed event encoding's separate limitation is Proposition 15. Neither example is a general non-reducibility result.

A successful reduction would still have to control the endpoint term, not the whole path, along with the prefix price and changing expert mixture. Theorem 10 does so by its own interval correction and cash argument. I found no direct implication of that result from these three statements alone. The defensible claim remains the joint causal rate. The new proof and certificate obstruction are support for it. An independent reviewer could still discover a shorter composition.
