# Credit risk portfolio

**[Explore three lending decisions](https://susayold.github.io/credit-risk-portfolio/)** · [Vietnamese mortgage dashboard](https://susayold.github.io/credit-risk-portfolio/review.html)

**[European recovery and offer studies](https://susayold.github.io/credit-risk-portfolio/outcomes.html)** · [Methods](evidence.md)

Personal research on consumer lending and mortgage performance. Each case connects a quantitative result to a decision and a limitation.

| Case | Result | Recommendation |
|---|---|---|
| [CreditParam](loss/report.md) | USD 128.52M forecast vs USD 136.94M observed nominal principal loss net of collections | Review amount mix before budgeting |
| [CreditOptima](selection/report.md) | Under adverse masking, inferred 7.96% vs 27.38% observed | Avoid extrapolating from approved loans alone |
| [Assurance Lab](validation/report.md) | Reconstructed third-party scorecard, AUC 0.595 and O/E 0.702 | Hold approval pending new validation |


## Power BI · Portfolio performance and recovery

Gross principal recovery rose from 16.30% to 31.76% across two snapshots of the same 71,179 loans. The mortgage, behavioral and offer studies use separate samples.

[![Portfolio performance and recovery · Recoveries](powerbi-preview/05-Portfolio.png)](powerbi-preview/05-Portfolio.png)

[01 Mortgage scenarios](powerbi-preview/01-Portfolio.png) · [02 Cohorts](powerbi-preview/02-Portfolio.png) · [03 Recalibration](powerbi-preview/03-Portfolio.png) · [04 Behavioral risk](powerbi-preview/04-Portfolio.png)  
[05 Recoveries](powerbi-preview/05-Portfolio.png) · [06 Offer response](powerbi-preview/06-Portfolio.png)

### Underwriting and three lending decisions

[![Debt service and facility size](corporate-underwriting/powerbi-preview/01-Underwrite.png)](corporate-underwriting/README.md)

[Explore cash flow, collateral and three lending decisions →](corporate-underwriting/README.md)

## Reproduce

Run `python verify.py`, `node check.cjs` and `node verify_review.cjs`. Open index.html offline. Code examples reconcile the included summaries. Raw data, individual predictions, credentials and private workflows are excluded. AUC and individual predictions cannot be recovered from totals.

## Data and credit

- [LendingClub archive v3](https://www.kaggle.com/datasets/wordsforthewise/lending-club) · CC0. Derived cohort summaries for 2012–14.
- [Daksh Balai's published model](https://github.com/DakshBalai/credit-risk-model/tree/422d1eca846cbdf504112852a8d8323406b6a58d) · arithmetic and empirical review only. No third-party weights included.
- [Mushava & Murray](https://zenodo.org/records/8401978) and [I-C Yeh](https://doi.org/10.24432/C55S3H) · CC BY 4.0. The Vietnamese supplement aggregates mortgage transitions and models existing cardholder risk. It includes hypothetical loss and pricing assumptions.
- [Karlan & Zinman](https://www.nber.org/papers/w19106) · published demand estimates for a separate sensitivity exercise.

The studies cover different populations, outcomes and time horizons. No claim of independent organizational review, live deployment or regulatory compliance.
