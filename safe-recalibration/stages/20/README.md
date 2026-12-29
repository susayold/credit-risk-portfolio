# GD20 · Direct audit of proposal repair and the encoded source

[Paper](manuscript.pdf) · [LaTeX](manuscript.tex) · [Editorial assessment in Vietnamese](REVIEW.md) · [Proof notes](review_ranges.tsv) · [References](references.csv)

This is a research preprint. It has undergone an internal audit with AI assistance. It has not been submitted or independently refereed. The signed gain of a proposal, its encoded reward and regret to a feasible expert are three different quantities.

## Main change

Theorem 15 now identifies the finite universal repair game with a particular binary game. At a fixed delay schedule it suffices to consider the largest possible proposal every round and endpoint outcomes. A decoder for the binary game extends to all real outcomes by averaging actions over revealed virtual bits, scaling by the proposal and assigning a virtual probability only on release. The finite program is exponential. It does not replace the polynomial expert algorithm of [stage 19](../19/fast.py).

Proposition 16 is an existence result about a constructed source. Its four-strategy Hedge calculation uses a switcher internally. The original three experts are feasible. A source's regret guarantee and its encoded feasibility alone cannot bound the loss of an arbitrary repair to the source at the desired order. This does not exclude a pacing algorithm with a joint regret analysis.

## Reproduction

From the research root, use Python 3.12 on Linux.

```bash
python -m pip install -r stages/20/requirements.txt
bash stages/20/reproduce.sh
python verify.py
bash stages/20/build.sh /tmp/rebuilt-gd20.pdf
```

The default replay does not use network access after installation. The optional LaTeX build needs the style file in the same directory or downloads the pinned version and verifies its hash. The private manuscript package contains that file. Keep the directory for stage 19 in place. This stage replays the new checks only. Earlier benchmark and financial outputs retain their original protocols.

| File | What it checks |
|---|---|
| [repair.py](repair.py) | Binary and expanded LPs. HiGHS proposes a solution. Fraction arithmetic verifies every row, variable bound, dual sign, free-variable condition and equality of objectives. Every candidate must pass. |
| [Repair values](results/repair_values.csv) | Endpoints in zero-based slots, exclusive. A value T denotes censoring through the end. Blank expanded cells are untested. All recorded optima are exact rational values. |
| [source.py](source.py) | Exact credit, discrepancy, cost, pointwise gain and large-instance tests. The exponential-weights recursion uses 60 decimal digits and a tolerance of 1e-49. |
| [Source table](results/source.csv) | Nine exhaustive trees. The largest regret is taken over four internal strategies and thus also bounds regret to the three original experts. The minimum margin is the slack in the switcher conversion, not a lower estimate of correction loss. |
| [Line review](review_ranges.tsv) | Original stage 19 LaTeX source lines, inclusive and contiguous. Adjacent lines in one derivation share a note. The original restart proposition remains archived. The clock example moved into Section 3. |
| [verify_source.py](verify_source.py) | Structural checks for the line map, references, theorem numbers and selected format limits. A complete line map is not machine verification of a proof. |
| [References](references.csv) | Citation key, version or published landing page, checked statement and local PDF hash. Publisher and preprint pagination may differ. Third-party PDFs are excluded from this public tree. |

The exact dual check uses nonpositive multipliers y for constraints Ax ≤ b of a minimization problem. For residual d = c − Aᵀy the lower certificate is bᵀy plus the sum of min(dⱼlⱼ,dⱼuⱼ) on bounded variables. Every free coordinate must have zero residual. No numerical tolerance is used for this equality.

The author-specific cover letter, proposed referee list, addresses and declarations are kept outside GitHub. The repository is for reproducibility and does not constitute a journal filing.
