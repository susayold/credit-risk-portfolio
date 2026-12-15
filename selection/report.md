# Selection and pricing

**Reject simple extrapolation.** For 2012–14, 423,810 issued loans (411,274 resolved across both terms) and 3,031,917 positive-amount rejection records were available. Application month differs from issue month. Repeats and unfunded approvals are unknown. No raw approval rate is inferred.

## Selection challenge

Stratify requested or issued principal at 5k, 10k, 15k and 20k USD. Rows contain resolved, bad, rejected and issued counts. Under equal within-band odds, rejected applications would have a 16.26% event rate. Vary rejected odds between 0.5 and 4 times observed and the estimate spans 8.87%–43.48%. These are unverified assumptions.

In 2014 resolved 36-month loans only, mask 60% of bad and 25% of good outcomes in expectation (seed 83). Estimate from the remaining cases by amount then unmask. Observed 27.38% versus inferred 7.96%. These are real outcomes with artificial missingness. The check demonstrates bias when outcomes drive selection. It cannot reveal true reject performance.

## Pricing challenge

Rates store count, events, mean percent rate and cumulative nominal cash surplus divided by funding in five APR bands ending 8, 12, 16, 20 and above. Cash surplus includes principal, interest and net recoveries less funding. No funding, operating or time costs. In 2014 event rates rose from 4.53% to 27.98% between extreme bands. Surplus was 9.40% for the middle band and 8.87% for the highest. Risk selection precludes a causal interpretation.

Separately, [Karlan & Zinman, NBER working paper 19106](https://www.nber.org/papers/w19106) report Mexican randomized credit elasticities. Apply constant elasticities −1.1, −1.9 and −2.9 only as separate sensitivities. For baseline volume 100, a relative 10% increase gives 90.05, 83.44 and 75.85. No coefficient is fitted on US offers. Before changing prices obtain eligible offers, acceptance and repayments under defensible assignment.


[Source information](../README.md) · [Inputs](lc_input.json) · [Code](lc_review.py)
