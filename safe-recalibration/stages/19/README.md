# GD19 · Exact acceleration and the cost of repairing proposals

[Preprint](manuscript.pdf) · [LaTeX](manuscript.tex) · [Assessment in Vietnamese](REVIEW.md) · [Benchmark](measurements/summary.csv) · [Audit outputs](results)

This stage preserves the rational policy of GD18, extends the multi-resource discussion to a decoder allowed to change its actions, and cross-checks the joint rate. The new repair guarantee concerns loss to an unrestricted proposal. The benchmark in the main minimax theorem remains a feasible fixed expert. The paper is an AI-assisted research draft, pending independent review.

## Run the accelerated policy

From this folder use Python 3.12. The policy itself needs only the standard library.

```python
from fractions import Fraction as F
from fast import BitAnytime, BitPolicy

a = BitAnytime(4, 3, F(1,2))
x0 = a.update([0, 1, 1, 0], [])
x1 = a.update([0, 1, 0, 1], [(0, -2**60)])
fixed = BitPolicy(4, 3, F(1,2), 8)
```

Pass every indexed release before making the current decision, using zero-based issue IDs. The advice must satisfy the public bounds and the replay constraints of Section 2. Use integers, Fraction or exact decimal strings, and keep returned actions rational. A binary float is interpreted as the exact number it stores. The bit theorem assumes explicit binary numerators and denominators. Untrusted inputs, rounded outputs and production credit decisions are outside this prototype. See [the GD17 numerical failure](../18/results/witness.csv).

## Reproduce from the research root

```bash
python -m pip install -r stages/19/requirements.txt
bash stages/19/reproduce.sh
python verify.py
cd stages/19
output=$(mktemp -d)
python benchmark.py "$output"
bash build.sh "$output/rebuilt.pdf"
```

Use Linux for RSS measurements. The default test compares with unmodified GD18, including a slow exact Taylor calculation on wide denominators that can take several minutes. The optional argument --quick shares only the accelerated exponential in the 12 width tests. It still checks the separate 144 Taylor cases against the original. The script rebuilds deterministic tables in a temporary directory and recomputes medians from archived timings. Measurements on a new CPU should differ. The build uses the pinned JMLR style in the manuscript bundle or retrieves it when absent. The earlier stages 13, 15, 17 and 18 are required for reference tests.

## Evidence map

| Question | Source | Evidence and limits |
|---|---|---|
| Same bit policy | [fast.py](fast.py), [stress.py](stress.py) | Grid gradients by integer ratios, exact early Taylor floor, dirty-suffix replay and shared-denominator certificate. Compare shared fields, reversed arrival order, exact absolute-error cash replay, extreme magnitudes, huge capacity and boundaries on both sides of a regime switch. |
| Memory | [widths](results/widths.csv) | Largest numerator or denominator in the action and persistent state. Local temporaries and peak process RSS are different quantities. |
| Speed | [benchmark.py](benchmark.py), [runs](measurements/runs.csv) | Seeds 1804–1806, one process per run, rotating order, 75 s limit, only update calls timed. Ratio of median times for GD18 and GD19. No GD18 run at 1024. Hash covers the serialized sequence of exact outputs. |
| Information lower witness | [games.py](games.py), [bins](results/bins.csv) | HiGHS optimizes each restricted binary game. A slot grid of denominator 6k selects the bin assignment, with no assertion of continuous optimality. |
| Private windows | [windows.py](windows.py), [counts](results/windows.json) | Rational replay with fixed price paths, both directions, caps 5/2 and 3, h in 1, 9, 25, 60, half-lengths 2 and 4, and lags 1, 2 and 100. No production imports. |
| Proposal repair | [games.py](games.py), [decoder LP](results/decoder_lp.csv) | LP on endpoint labels, action per history and full reservations at every prefix. These restricted values need not equal the unrestricted game. |
| Low-regret encoded source | [decoder.py](decoder.py), [means](results/repair_means.csv) | Constructed Hedge mixture and two repairs. Floating diagnostics with seeds 1900–1911. See [all trials](results/repair.csv). Negative expert regret is possible. No implementation of Braverman et al. is claimed. |

The protocol and inputs are archived in [protocol.sha256](protocol.sha256), with separately hashed timing code in [timed.sha256](timed.sha256). This is an exploratory study. The previous literature inventory is retained with hashes in [references.csv](references.csv). For the reduction see Braverman et al. v1, Assumption 2.1, Theorems 4.6 and 5.5. Third-party papers are excluded from the public repository. There was no new financial holdout or external referee.
