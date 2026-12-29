# GD22 · Joint resource prices, delay drift and a zero-preserving decoder

[Preprint](manuscript.pdf) · [TeX](manuscript.tex) · [Proof audit](AUDIT.md) · [Vietnamese report](REVIEW.md) · [References](references.csv)

This is an AI-assisted internal review. The paper has not been externally refereed or submitted. Section 8.3 changes the policy in stages 17–21. A quadratic price controls the small regime, a rational potential replaces the exponential in the intermediate regime, and a reserve is charged before each issue. Proposition 17 limits zero-preserving decoders of a generic source. It is not a lower bound for an unrestricted learner or an implementation of a published controller.

## Use

From the research root run `python verify.py` and `bash stages/22/reproduce.sh` on Linux with Python 3.12, sha256sum and cmp. No package installation is required for this stage. It reads stage 19's fast.py and the stage 21 LaTeX source. To rebuild the PDF run `bash stages/22/build.sh` with pdflatex, the JMLR style in this folder or network access for the hash-checked style. The separate output is manuscript-rebuilt.pdf.

In the stage directory, a minimal call is

```python
from fractions import Fraction as Q
from policy import BitAnytime
learner = BitAnytime(K=2, h=4, e=Q(1,2))
first = learner.update([0,1], [])
second = learner.update([1,0], [(0,Q(1,3))])
```

Release identifiers are zero based. Include all newly returned indexed labels before issuing the next action. Supply exact rational inputs and valid expert advice within the public action bound. BitPolicy assumes full expert balances at the beginning of a fresh fixed-length phase. BitAnytime starts a fresh phase on each level increase and does not reuse earlier learner income. Its local cash field is not the global outstanding ledger.

## Checks

* [movement.py](movement.py) tests arbitrary simplex paths, scalar projection, censoring and the sign of discard terms. It uses Decimal precision 60, tolerance 1e-42 and seed 2207. [Results](results/movement.json).
* [policy.py](policy.py) implements the new rational policy. [events.py](events.py) uses a charge replay from scratch to audit actions, plus synthetic vertex sequences and old policy weights. Event tests cover positive small and middle capacities. The original exponential inequalities are checked at precision 70, tolerance 1e-48. New potential checks use fractions. The audit uses the same stage 19 grid and restart routines through adapted code, so this does not independently certify those routines. [Results](results/events.json).
* [surplus.py](surplus.py) enumerates every binary initial block at n=5,7,10. It uses the most profitable wait outcomes for the unit comparator and merges tail paths with the same length and signed sum, keeping the smallest cumulative source gain. The reported represented path counts are not independent simulations. Decimal precision is 60. Its separate analytic certificate uses fractions. [Results](results/surplus.json).
* [diagnostic.py](diagnostic.py) runs the additional two-block example with 32 seeds in binary64. Values are stored to six decimals. The outcome on the tail is always one. The override changes only the waiting actions. This is an illustrative diagnostic, not an estimate for a production system. [Results](results/diagnostic.csv).

The two-block construction and diagnostic were added after the [initial plan](protocol.md). The stage 21 appendix remains available in its original version. Numerical benchmarks for the old price cannot be attributed to this implementation. All public files here exclude private submission material and third-party papers.
