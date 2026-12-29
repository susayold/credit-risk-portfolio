# GD22 testing plan, 29 December 2026

Target is the stage 21 manuscript on branch research/safe-recalibration at df0055b0485933c0353a788abe5198ce75c9e857. This is an internal numerical and analytic challenge, with no human peer review. The two candidate replacement potentials were derived before these tests.

* Test Lemma 7 on arbitrary simplex paths, anchors near the boundary and jumps through saturation. Check the coordinate and summed inequalities. Include a deliberately broken sign or an omitted correction.
* Test Lemma 9 with batch releases, censorship, both truncations, endpoint behavior, the passage from release order to issue order and the terminal comparison for all prefixes. Include deliberate failures. Separate high precision experiments from exact arithmetic.
* Attack Theorem 10 event by event on actual policy paths and independently chosen adversarial weights. Check stored issue weights, quantities before and after releases, local potentials, price pairing and cancellation. Check both the original exponential calculation and its rational alternative. Exercise each of the three regimes and anytime restarts.
* Try a joint price and delayed-drift reduction. Test reordering, the need for a record, and the effect of replacing issue weights by current weights. Do not infer impossibility of other reductions from a failing candidate.
* Archive negative controls, scripts, source locations, full aggregate outputs, and a shorter English draft. No fresh financial data or external journal submission.
