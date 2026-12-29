# Stage 17 · A constructive joint rate

[Preprint](manuscript.pdf) · [LaTeX](manuscript.tex) · [Review in Vietnamese](REVIEW.md) · [Reference implementation](joint.py) · [Results](results)

Theorem 10 gives a proposed polynomial real-arithmetic implementation of Theorem 2. Sections 8.1–8.5 are the new pathwise upper proof. Section 8.6 tests a class of reductions to Braverman et al. This is an internal preprint, pending independent audit. No submission has occurred.

## Run the policy

From this directory with NumPy installed, keeping the relative layout of stages 13 and 15, run the following example.

```python
from joint import Anytime
learner = Anytime(K=2, h=4, e=0.5)
a0 = learner.update([0.0, 1.0], [])
a1 = learner.update([0.0, 1.0], [(0, 0.6)])
```

Here e is the excess over two. The second argument of update contains every arriving pair (original zero-based issue ID, outcome), each exactly once. The policy receives no future release times. Use Joint(K,h,e,N) for a known length N. Each phase assumes experts start with balance h. A globally feasible stream from zero also satisfies this relaxed phase assumption. The caller must supply feasible expert advice and common bounds. The learner starts each phase with zero, and never reuses earlier reserves. The proof uses exact arithmetic, including comparisons, exponentials, logarithms and square roots. The NumPy implementation is a research demonstration. It checks solver gaps but is not a certified numerical implementation.

## Reproduce

Use Python 3.12 with requirements.txt. From the research root run `bash stages/17/reproduce.sh` with assertions enabled, then `python verify.py`. No network or proprietary datasets are needed. Source code for earlier helpers is locked in protocol.sha256. Build a separate PDF using `bash stages/17/build.sh` with TeX Live, Times fonts, AMS fonts, natbib, booktabs, hyperref and sha256sum. The script uses a supplied jmlr2e.sty or downloads the official style with curl and checks its hash. Typesetting timestamps can change the PDF hash.

* test_policy.py computes runs.csv and policy.json. Pattern IDs 0–4 mean immediate, random lag, groups of ten, censored, and delays correlated with a future outcome. Iterations count simplex steps for the small and middle branches, certificate iterations for anytime runs and are omitted for the older large branch. The final column counts potential events or anytime phases. No comparison of the different iteration types is intended.
* stress.py uses unequal prior weights, exact gain inequalities, and additional full-initial-balance stress tests with identical experts. Stress patterns are continual bad outcomes, alternating spending and saving bursts with immediate feedback, and two lagged variants. The first two patterns have unit delays. The 324 conversion tests check scalar inequalities only.
* independent.py recovers the ledger by scanning suffix sums rather than using the dyadic tree. It uses production weights, checks event and cumulative potential bounds, and reproduces the one-sided clipping witness. Its cases are separate from runs.csv.
* The testing protocol was written after derivation and before numerical tests. Initial logging failed on a missing event count for the large branch. That field is now initialized to zero. The small-regime coefficient was increased from 4 to 6 to use one common energy allowance. Low activation in the original runs motivated added stress cases and the suffix audit. The final tests were rerun from the release archive.
* references.csv lists URLs, checked passages and SHA-256 values for the private papers. The Braverman comparison uses arXiv:2610.11074v1, sections 2, 4 and 5. Paper PDFs by others are excluded from this public repository.
