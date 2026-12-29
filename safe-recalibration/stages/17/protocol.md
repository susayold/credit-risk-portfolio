# Stage 17 development audit · 29 December 2026

Exploratory audit. Written after the proposed proof and before its implementation tests. No pre-registration and no external review.

* Check a second, pathwise upper proof without a prior or compactness. Inspect one-sided clipping and the last positive scalar decision, the gain inequality at both kinks, changes of the tilted potential on individual releases, paired prices and the simplex response.
* Attack the prior proof on histories with unequal probabilities, hidden fees, zero-mass extensions and overflow. Check whether the assumptions actually cover each example.
* Exercise all regimes and the horizon-free restart, including order reversals in batches, no feedback, fractional counts, and independent replay with actual reservations. Check the complexity oracle against a separate optimizer on small schedules. Include operation counts. No inference of rates from short simulations.
* Attempt both direct and filled-cost reductions to Braverman et al. Include exact parameter accounting and preserve a copy of the source in the private reading archive.
