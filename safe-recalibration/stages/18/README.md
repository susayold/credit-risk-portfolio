# GD18 · Exact budget decisions under hidden release times

[Paper](manuscript.pdf) · [Source](manuscript.tex) · [Review in Vietnamese](REVIEW.md) · [Counterexample](results/witness.csv) · [Paired medians](measurements/matched_medians.csv)

**Safety warning.** The preserved stage 17 binary64 code exceeds its budget on a legal stream in this archive. Use the rational policy for the proposed bit guarantee. This is a research implementation awaiting external review. No live loan decisions or new financial data were used.

## Running the rational policy

Python 3.12 standard library suffices for rational.py. Use integer inputs, Fraction objects or exact decimal strings. A float converts to the rational number represented by its binary value. Each call accepts current advice and all indexed releases received before this issue, with zero-based indices. Each issue is released at most once. Pass only feasible advice in [0,D] with D at most 2+epsilon. The caller must enforce the expert ledger assumptions in Section 2. Keep the returned Fraction exact to preserve the guarantee.

```python
from fractions import Fraction
from rational import BitAnytime, BitPolicy

learner = BitAnytime(4, 3, Fraction(1, 2))
a0 = learner.update([0,1,1,0], [])
a1 = learner.update([0,1,0,1], [(0, -2**60)])
fixed = BitPolicy(4, 3, Fraction(1, 2), 8)
```

Theorem 10 remains a real-arithmetic statement. Theorem 13 replaces the regularizer, scalar smoothing, simplex solve and restart certificate. It controls the rational policy on its own trajectory. Guarded in stable.py retains the old optimizer with clipped labels and an exact external cash check on returned actions. It may diverge from its internal state after a clamp or fail if the internal solver raises. There is no regret theorem for this wrapper.

## Reproduction from the research root

```bash
python -m pip install -r stages/18/requirements.txt
bash stages/18/reproduce.sh
python verify.py
cd stages/18
run=$(mktemp -d)
python bench.py "$run"
python compare.py "$run"
python stats.py "$run"
bash build.sh "$run/rebuilt.pdf"
```

Reproduction uses the original stages 13, 15 and 17 and never rewrites the archived tables. Timings are rerun separately on Linux. The PDF build needs a LaTeX installation and the pinned jmlr2e.sty in this directory or network access. The standalone manuscript bundle includes the style. Check [protocol](protocol.md) and [locked inputs](protocol.sha256). The benchmark and rational implementations were developed after the protocol. They are covered by the final inventory, not by preregistration.

* probe.py generates the numerical failure family. audit.py replays all emitted actions exactly, checks the arithmetic primitives and tests the inequalities in the pacing argument. The audit expects the original control to fail. A zero in first_violation means no violation.
* independent.py computes fees by absolute differences and reconstructs expert balances anew. It uses the same optimizer. It also tests the certificate against six nonuniform partitions with known optima.
* bench.py records 45 original runs with seeds 1800–1802 and a 30 second process limit. Batches clear at multiples of 16 in zero-based time. The mixed schedule has lag 1–16. Hidden labels are censored. The original timing suite uses tolerance 1e-7.
* compare.py records 54 matched runs with seeds 1804–1806 and a 45 second process limit. The first attempt passed Fraction(1,2) to a NumPy path and encountered three casting errors. measurements/first_attempt.csv is retained and excluded from every reported median. The full suite was rerun with exactly representable 0.5. Cash checks use exact returned values. The regret column is descriptive floating-point arithmetic.
* Each timing covers the sequence of update calls only. Memory is peak process RSS including imports and measurement code. max_output_bits is the largest numerator or denominator width over the returned actions. It measures neither working precision nor memory. Guard changes include any output clamp, including tiny overshoots of the advice bound.
* [Literature inventory](references.csv) preserves the earlier PDF hashes and page map. The main comparison here uses Braverman et al. v1, Assumption 2.1, the subpacing definition, (4), (20)–(21) and (32)–(33). Third-party PDFs are excluded from this public tree. The separate binary game and its verification remain in the stage 17 archive.
