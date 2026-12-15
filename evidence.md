# European portfolios · Outcome and recovery challenges

[Interactive report](https://susayold.github.io/credit-risk-portfolio/outcomes.html)

## Collections

The [July 2021 public archive](https://www.kaggle.com/datasets/sid321axn/bondora-peer-to-peer-lending-loan-data) and [Bondora release 387](https://www.kaggle.com/datasets/marcobeyer/bondora-p2p-loans) match 179,228 case-sensitive loan IDs. Starting with positive default principal, require stable default date, exposure change below 0.01 and both recovery values. Of 71,179 qualifying loans, 39,414 increased collections. Cumulative gross principal recovery rose from 16.30% to 31.76% of starting default principal. The increase totals EUR 26.51M. This compares cumulative balances. The dates and costs of every collection are unknown.

## Offer cost and response

B. van Dongen, [BPI Challenge 2017 Offer log v2](https://doi.org/10.4121/12705737.v2), 4TU.ResearchData. Retain the first sent offer per application during 2016. Estimate monthly yield j from principal P, monthly cost C and term n using P = C × (1 − (1+j)^−n) / j. Compound over twelve months. The result assumes a level-payment fully funded loan. It does not establish disclosed APR.

Within month, term and principal band (5k, 10k, 20k, 40k cutoffs), compare offers above the median yield with the rest. Keep both groups of at least 20. Apply identical weights by stratum size. Of 31,252 eligible offers, 7,885 form 76 comparable strata. Approximate intervals use independent binomial variances conditional on strata. The return rate difference is −0.98 percentage points (−3.22 to +1.25). The acceptance event difference is −3.36 points (−5.57 to −1.15). These are separate process outcomes. Price assignment was not randomized.

[South African second-look study, draft Table 8A](https://www.povertyactionlab.org/sites/default/files/research-paper/62_39%20Expanding%20Credit%20Access%20South%20Africa.pdf#page=47) provides separate evidence. The rounded full-payment share implies 123 of 172 initially declined then funded cases paid in full by the observation date. This does not reveal the missing outcomes on never-funded applications.

## Data quality

Two later versions, 190 and 387, share 400,170 loan IDs and a maximum recorded default date of 23 May 2024. No progression was detected in monitored outcomes for the selected groups. Use observed data clocks rather than release dates. From the earlier release, select loans with positive balance, known arrears, stable amount, dates and original maturity through that cutoff. Default by original maturity was recorded on 2,838 of 23,990 current accounts and 1,350 of 3,097 overdue accounts. The stress slider varies the fraction of unresolved accounts assumed to have a missing event. No causal, regulatory or population-wide estimate is implied.

Only aggregate results are embedded. The following code checks the main numerical claims from the displayed totals.
