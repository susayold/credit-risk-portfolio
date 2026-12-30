# Internal JMLR referee simulation · Stage 31

**Editorial assessment — major revision before submission.** This is a structured adversarial reading by the same research assistant. No external reviewer or editor has been consulted. Numbering follows the 31-page version. The application is mathematical online prediction. There is no new evidence here for a deployed credit intervention.

## Referee A · Statistical decision theory

**Question.** Does a strategy chosen with knowledge of the prior become a single causal strategy for every hidden schedule? What can be observed when no outcome arrives?

**Sections 1–2 and Theorem 1.** Exogenous streams allow arbitrary dependence between delays and outcomes. Missing releases refine the observed history. An adversary that reacts to the learner's private actions would change the strategy-space argument. Keep the reservation ledger for the learner separate from capped expert replay. The lower bound relaxes only the learner's obligations. Check the information scale at next-round and completely censored feedback. In the latter case it reaches T, so no additional dependence on storage can improve the order. The fixed-m constants above two should never be used uniformly as m decreases to two.

**Section 3, Theorem 2 and Lemma 3.** The posterior at release is indexed by a random time. For an unresolved item the extra terminal observation used in the analysis must not become an input to a real decision. When converting a signed posterior contrast to a scalar gain, the centering term uses the issue history. A revealed label alone may fail to encode the full history at release. The persistent indexed history specified in the paper is important here.

I tried breaking the stopped process by selecting only positive innovations. That produces a positive mean even for a single fair sign. The proof survives because inclusion of observation i uses the past overflow sum. At zero excess use the empty stopping interval. At zero capacity the balance projection vanishes identically. The new potential cancels quadratic innovation terms. Its remaining coefficient is measurable with respect to the old history. The factor eight follows from the lower bound on the terminal potential and the initial value. The simpler proof removes a possible indexing ambiguity in optional sampling.

For the prior removal step a separate action table for each stream would be invalid. I checked that matching observations share coordinates and that feasibility is convex on fixed streams. The upper image is closed in finite dimension since a convergent sequence of upper bounds admits a convergent subsequence of feasible witnesses in this finite problem. Extending a positive-support strategy to zero-weight streams works because old reservations are observable and future refunds can only help. A nonconvex two-action test fails this inference. The new Lean proof verifies the separation and finite-intersection arguments under explicit hypotheses.

**Residual concern.** The proof still needs a human check of the posterior-to-forecast loss bound, the treatment of censored observations, and the phase-length comparison for every prefix. A correct finite-prior argument alone cannot imply an anytime rate. The constructive proof shares the interval and scalar estimates, so agreement of the two upper proofs is only partly independent.

## Referee B · Online optimization and lower bounds

**Sections 4–5, Proposition 4 and Lemmas 5–7.** The solver needs a first-order gap for its stated objective. A statement that it finds a global maximizer would need separate justification. Test ties at the skip threshold, several releases at once and a final period without a release. In Lemma 5 the skipped intervals must be disjoint for every charge counted and the forced waiting tail must be counted once.

In Lemma 6 the next replayed balance may jump upward. Bounding its square by the previous cap would be invalid. The revision splits the difference at the intermediate squared projection H_s. The coefficient difference multiplies H_s, which obeys the old bound. In Lemma 7 the energy at r−1 depends on the solve at r. It cannot set the price before that solve. The lag and even/odd sums are material, especially at saturation. The local identities in the prior formalization leave the vector-to-scalar comparison for a specialist to verify.

**Section 6 and the lower half of Theorems 1–2.** I attacked the Gaussian assignment by splitting an interval at a bin boundary and by giving it zero mass. The longest piece retains at least half the mass until the full-bin bound applies. An independent fair sign suffices at zero mass. A sign revealed before issue i uses strictly earlier slots. Expert bin choices depend on the fixed schedule in this lower-bound construction, while the winning column may depend on the realized Gaussian signs. Neither choice should encode an unrevealed sign in current advice.

The spending adversary has the greatest unresolved verification burden. Conditional on the price path the planned comparator permits a clipping estimate. A learner upper bound must instead use a filtration in which the next price change is centered. Interchanging those two conditionings would invalidate the proof. Check each idle or discarded window using only the fixed schedule or past price information, including windows with outstanding labels from a previous block. The two lower bounds combine via max(a,b) ≥ (a+b)/2 after choosing a common game. They need not hold on the same realized stream. No full lower-bound theorem was checked by Lean.

**Sections 7–8, Theorem 8, Lemma 9, Theorem 10, Lemma 11 and Proposition 12.** Theorem 8 alone leaves the intermediate range open. When k=1 the two breakpoints coincide. For k>1 a reader should test an instance where the intermediate term also exceeds the information cost. One example takes T=n^8, ε=1/n, h=n^6, k=n² with immediate feedback. The information cost is n^5, the middle regime costs n^(11/2) and both competing terms are n^6. This is a genuine separation between displayed guarantees, subject to an exponentially large expert class.

The symmetric scalar projection of Lemma 9 is unsafe as a substitute in the one-sided cash argument of Lemma 11. In stage 30's issue-31 witness the prior sum is −10, yet symmetric clipping yields price 3/8 while upper-only clipping yields zero. This attacks the substitution. Lemma 9 itself asks only for a prefix comparison. For Theorem 10 check that the reserved replay is known on skips, that a refund is paired with the issue weight before charging drift, and that batch charges are aggregated once. Proposition 12 concerns a particular direct reduction. General impossibility of pacing reductions does not follow.

**Residual concern.** The strongest selling point is the single causal policy attaining the joint three-regime guarantee. The offline interval term already admits a deletion argument using the temporal feedback graph dual. The related-work audit explicitly concedes this. A skeptical reviewer may still seek a shorter simultaneous reduction. Supply the closest competing guarantee and its hypotheses when defending novelty.

## Referee C · Computation, reproducibility and presentation

**Section 9, Theorem 13.** A tiny floating error can change an entire skip history. An exact rational policy needs its own regret argument. The revised bit accounting gives explicit bounds for fresh sums, mesh roots and transfers. An unrounded product involving a previous full ledger in each new term could destroy those bounds. The common-denominator and reset arguments are central. Ask a specialist to trace one phase with repeated replays and a dyadic restart solve, from input bits through gradients and actions. The proof gives a polynomial in T, K and L. This permits large powers of the actual horizon and expert count.

**Section 10, Propositions 14–15 and Theorems 16–17.** The fixed encoding uses a known horizon. The alternating-batch example is informative precisely because it identifies the drift that this encoding pays. In the corrected event process the release slot must still cover the pending item immediately before processing the event. Pushing mass to the most recent issue and lifting back to issue events both require this convention. Keep h positive for the one-resource claims. Logarithmically many width changes per anchor do not give logarithmic total runtime. These results establish a more limited rate than the main theorem. Moving the fixed-encoding details to an appendix could improve focus if space becomes tight.

**Section 11 and references.** Exact checks are valuable for falsification. They are small synthetic processes. The 126 solver runs come from stage 28. Agreement on 42 paths concerns two implementations, and the rational method lost on 19 of 36 paired paths. Reporting this avoids overclaiming. The stage 31 citation check compares keys, counts and cross-references. It does not validate every source theorem. The earlier literature assessment is retained with its limitations. Keep the 38-page version as a research record. Use the concise version for review.

## Editorial response record

| Concern | Action in this revision | Remaining decision |
|---|---|---|
| Possible proof cycle | Introduction now states dependencies | Independently read both shared lemmas |
| Stopping-time leakage | Direct potential, atom-level proof and negative control | Confirm game-specific drift and terminal history |
| Nonconstructive minimax | Upper-image argument and compact extension formalized | Verify prior bound and restart instantiation |
| Replay jump | Intermediate square made explicit | Review vector movement and saturation |
| Bit growth | Explicit width and transfer bounds plus Lean checks | Trace the concrete solver and total cost |
| Novelty and scope | Credit known-schedule reduction and limit pacing claims | Recheck nearest papers at submission |
| Author responsibility | Retain preprint and AI disclosure | Author approval, conflicts, overlap and final cover letter |

No counterexample to the stated main rate emerged in this revision. That observation cannot establish correctness or priority. The next high-value review is an outside reading of the two lower-bound filtrations and the rational policy, followed by author decisions about the scope of Section 10. Full mechanization is optional for submission.
