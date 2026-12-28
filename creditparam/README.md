# CreditParam | Mortgage backtesting & early warning

[Interactive study](https://susayold.github.io/credit-risk-portfolio/creditparam/) · [Decision memo](evidence/Decision-Memo.pdf) · [Validation report](evidence/Validation-Report.pdf) · [Workbook](evidence/CreditParam.xlsx) · [Protocol](Protocol.md)

Independent retrospective study by Nguyễn Phạm Khôi Nguyên. Adapted aggregate results from [Jonah Mushava & Mike Murray, Zenodo v2](https://zenodo.org/records/8401978), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). US mortgage performance. One loan is one file. D3+ means three or more missed payments. It does not identify a regulatory default. No individual records, underwriting actions, bank-specific loss or prevented-event claims.

## Power BI · CreditParam

Across two mortgage vintages, recalibration brings expected events closer to the 2,879 observed defaults. Both forecasts still overestimate risk.

[![CreditParam · Does recalibration hold up?](docs/bi-gallery/01.png)](docs/bi-gallery/01.png)

<details>
<summary>Browse the remaining report pages</summary>

**02 · When the mortgage cycle turned**

[![CreditParam · When the mortgage cycle turned](docs/bi-gallery/02.png)](docs/bi-gallery/02.png)

**03 · Ranking versus calibration**

[![CreditParam · Ranking versus calibration](docs/bi-gallery/03.png)](docs/bi-gallery/03.png)

**04 · Where the forecast misses**

[![CreditParam · Where the forecast misses](docs/bi-gallery/04.png)](docs/bi-gallery/04.png)

**05 · Delinquency migration**

[![CreditParam · Delinquency migration](docs/bi-gallery/05.png)](docs/bi-gallery/05.png)

**06 · Mortgage loss under stress**

[![CreditParam · Mortgage loss under stress](docs/bi-gallery/06.png)](docs/bi-gallery/06.png)

**07 · How much loss can we observe?**

[![CreditParam · How much loss can we observe?](docs/bi-gallery/07.png)](docs/bi-gallery/07.png)

**08 · Lifetime loss by loan size**

[![CreditParam · Lifetime loss by loan size](docs/bi-gallery/08.png)](docs/bi-gallery/08.png)

**09 · Collections between snapshots**

[![CreditParam · Collections between snapshots](docs/bi-gallery/09.png)](docs/bi-gallery/09.png)

**10 · Remaining term and discounting**

[![CreditParam · Remaining term and discounting](docs/bi-gallery/10.png)](docs/bi-gallery/10.png)

</details>

## First D3

The 12-month grouped model uses starting rate, balance and arrears. It accumulates monthly hazards of first D3+ while accounting for competing payoffs and other exits. The first eligible report has positive balance, age 0–6 months and no current D3+. Train on Q1 2015 and Q1 2017 with label windows ending before test observation starts. Test on Q1 2019 and Q1 2020. First D3+ wins exit ties. Known counts drop one unresolved loan per test. The cumulative incidence estimate retains observed months until a gap. Overlapping calendars are possible.

Hold deployment. Forecasts go from overprediction to severe underprediction, with worse Brier than the common-rate baseline in both vintages. Check prepayments, reporting and sample composition before attributing the error to a specific cause. The newer four-month study is independent.

## Four-month model

See [sampling protocol](Protocol.md). Logistic regression trained on Q2 2020 uses age, contractual rate, log balance and current missed payments. A constant logit shift matches mean predicted risk to the Q4 2020 event rate. Labels cover the next four monthly reports. Unlike the first study, repeat events can qualify and exits win ties. Compare Q2 2021 with Q4 2021 using frozen training logit deciles. An intercept shift preserves ranking.

Review high scores first. Bands are sorted from 10 down to 1 in the [export](evidence/bands.csv). A fixed review limit chooses the largest complete prefix that fits. The next band's ordering is unknown. A review is a hypothetical use of resources. Remaining slots, precision, missed events, workload, marginal costs and historical capture should be considered together. The USD 2 and five-minute defaults are adjustable assumptions. Staff hours = files × minutes / 60. Cost per additional event = cost per file × next band size / next band events. Undefined ratios display a dash or blank.

## Dictionary

| Field | Meaning |
|---|---|
| history.known / n | Known labels and eligible loans in the 12-month model |
| history.d3 / expected / oe | First D3+ count, summed probabilities and observed divided by expected |
| history.payoff / pred_payoff | Observed and predicted payoff counts |
| history.interval | 95% Wilson interval for the observed rate divided by the fixed expected rate |
| audit.gates | Successive counts for age 0–24, D0–D2, positive balance, available rate |
| audit.reports | Follow-up months as YYYYMM and counts of archive rows in the age window, before linking to eligible files |
| audit.known / missing | Resolved and unresolved four-month outcomes |
| tests.original / updated | Same sample before and after intercept shift. Error reduction = 1 − absolute adjusted count error / absolute original count error |
| tests.bands | Arrays ordered from low to high score. Training count, evaluation count, observed cases, adjusted expected and original expected |
| psi | Sum of (training share − evaluation share) × log(training share / evaluation share), adding 0.5 per band |
| auc / ks / brier | ROC area, maximum TPR minus FPR, mean squared probability error |
| wilson_low / high | Approximate 95% interval for observed band rate. Ignores correlated borrowers, shared shocks and estimation error |
| share / coverage / precision / lift | Reviewed fraction, fraction of events in scope, event rate in scope and precision divided by overall event rate |
| pin / files / run | Research revision, SHA-256 of normalized aggregate sources and originating job identifier. These are provenance identifiers for private processing |

## Replication

From this directory, use Python 3.12, Node 22 or newer and a Chromium browser. On Windows the checks use Edge.

~~~sh
python build.py --check
node checks.cjs
python -m pip install openpyxl pypdf playwright
python -m playwright install chromium
python verify.py
python browser.py
~~~

[Aggregate receipt](evidence/receipt.json) and [notebook](Reconcile.ipynb) are sufficient for arithmetic checks. Public CI verifies the receipt digest and regenerates the snapshot and CSV in memory. For an authorized checkout of the exact research revision run python build.py PATH_TO_RESEARCH --check. This also checks source files against the public receipt. The hosted run uses Python 3.12, DuckDB 1.4.3, NumPy 2.2.6, pandas 2.3.3, scikit-learn 1.7.2 and SciPy 1.18.1. The private hosted job checks the archive, loan IDs, label windows, training fit, calibration and previous results. Public totals cannot re-estimate discrimination or reproduce loan-level predictions. The private notebook, raw records and credentials are excluded.

For a new release regenerate the evidence and workbook, run checks, and deploy the creditparam folder only. Preserve sibling pages. Revert the release commit if post-deployment checks fail.
