# Novelty audit · 1 January 2027

Question tested — can known results imply both a schedule-wise lower bound and one nonanticipating policy for all schedules, with reservation of pending steps and a storage-capped comparator? The target is the joint scale in Theorem 2. The claim concerns an exogenous, persistent, indexed feedback model. Missing data caused by the learner's own actions are outside its scope.

I searched for temporal feedback graphs with unknown schedules, online learning with hard budgets and adversarial delays, and optimal pacing. I checked the relevant portions of the following previously archived papers against their public records. File hashes were verified against the stage 29 inventory. This is a targeted comparison with selective full-text reading, not a systematic bibliography or an external referee opinion.

| Work and locator | Strongest transfer I could establish | What the transfer leaves open |
|---|---|---|
| [Gatmiry and Schneider, COLT 2024](https://proceedings.mlr.press/v247/gatmiry24b.html), program (7), Theorem 15 | For retained intervals the order-cover dual has the same value as the unclipped interval objective. Offline deletion recovers the unconstrained upper scale within a factor two. The shared-noise idea has precedent. | The deletion and graph solution may depend on future arrivals. Separate optimal actions for different completed graphs do not alone give equal actions at a shared observation history. |
| [Li and Li](https://arxiv.org/abs/2612.33697), Theorems 1 and 3 | The simulation perspective is directly relevant to the comparator information. Their counterexamples on general directed graphs warn against assuming all graph upper bounds are sharp. | These release graphs are transitive. Reversing the event order can invalidate the hard budget. Charges (0,2) are feasible with unit capacity and prompt release, while (2,0) is infeasible at issue one. This only tests direct reversal. |
| [Braverman et al.](https://arxiv.org/abs/2610.11074), Assumption 2.1, Algorithm 3, Theorems 4.6 and 5.5 | The shared resource price and expert potential have clear precedent. The encoded next-round case at h=√T already attains the information scale. The order of the fixed-excess storage term alone is weak evidence of priority. | With x=z=1 on every round, direct gain and harm give reward one at cost zero and need residual sum at least T. Encoding can overcome this. Proposition 15 only obstructs a specified algorithm on batches. No impossibility theorem for other encodings follows. |
| [Ryabchenko, Attias and Roy](https://arxiv.org/abs/2602.02634), equation (3), Theorem 5.2 | The delayed wrapper explains why a movement penalty can suffice for an unconstrained comparison. | A change to observation order does not also preserve legality in issue order. Late refunds must be priced with the original weights, with changes in the weight vector charged separately. |

### Strongest remaining objection

A more careful joint reduction could combine a graph algorithm, a pricing controller and a drift-corrected delayed wrapper. Failure of individual substitutions is insufficient to rule this out. To defeat the proposed novelty it would be enough to control both the causal movement cost and the price of the largest prefix excess within the same bound. A direct construction that does so without the posterior would overlap strongly with Theorem 10.

An informative stress case takes T=n^8, k=n², ε=1/n, h=n^6 and prompt feedback. Γ=n^5 and the three displayed budget terms have orders n^6, n^6 and n^(11/2). This separates the displayed guarantees, not the actual regret of every possible wrapper. Here the number of experts grows exponentially in n². For k=1 the intermediate regime is empty. The paper should retain both qualifications.

### Scope of the recommendation

Present the common causal policy and uniform transition in ε as the main research claims. Treat the paired-sign proof as a robustness check and the 85 formal declarations as supplementary support. The new derivation does not by itself prove originality. Before submission, ask a reader familiar with pacing to try the simultaneous reduction, and another to verify the two filtrations and restart oracle. No such outside review was commissioned.

The four PDFs are already preserved in Thu_vien_GD29.zip. The companion sources.csv records their exact names, versions and hashes. No third-party PDFs are redistributed on this branch.
