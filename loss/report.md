# LendingClub lifetime loss

**Do not transfer severity across products.** A closed-term study of 306,462 issued 36-month US consumer loans in 2012–14 found 40,596 charge-offs (13.25%). Each selected term cohort has complete endpoint status in this extract. No assumption of complete future collections.

## Recoveries and lifetime loss

Gross recoveries of USD 36.32M less USD 5.13M collection fees give USD 31.19M net against USD 280.81M of unpaid principal (funded less principal received). Nominal net severity 88.89%. If all net receipts were received 12 or 24 months later at an illustrative 8% discount, severity would be 89.71% or 90.48%. No dated workout ledger. Unpaid principal is a terminal proxy, not observed exposure at the default date.

## Vintage backtest

Fit on 2012–13 within five amount bands ending at 5k, 10k, 15k, 20k and above. For each 2014 band, multiply total funding by earlier count-based lifetime bad rate, the ratio of unpaid to funded principal among defaults and net severity. Using count probabilities on dollar exposure assumes no residual size effect inside a band. Forecast USD 128.52M, observed USD 136.94M. O/E 1.066. Investigate size mix and vintage drift before use. This is a retrospective nominal benchmark.

Input rows under units contain 2014 count, bad count, fit PD, principal ratio, severity, predicted and observed losses. Under loss the rows hold resolved count, charge-offs, unpaid principal, gross recoveries, fees, net severity and nonpositive denominator count. Under life the rows hold resolved, bad and original counts. Of 2014 bad accounts, 213 have missing or out-of-term last payments including 93 missing. Last payment is not a default timestamp. Do not use it to manufacture monthly hazards, SICR, regulatory EAD or an IFRS 9 allowance.


[Source information](../README.md) · [Inputs](lc_input.json) · [Code](lc_review.py)
