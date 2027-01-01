# Stage 33 · A schedule-wise information lower bound in Lean

1 January 2027 · [Preprint](manuscript.pdf) · [Source](manuscript.tex) · [Vietnamese report](REVIEW.md) · [Proof map and costs](AUDIT.md) · [Reduction tests](NOVELTY.md)

Based on stage 32 at 5fa36609952f77f991afd72382d350209ec05e8f. The 33-page preprint adds Proposition 18 and explicit cost accounting. No journal submission or independent external review.

## Reproduction from this directory

- Run `bash reproduce.sh` with Linux, bash, sha256sum and Python 3.12 to check archived hashes, dependency logs and the exact stress tests. This path does not run Lean.
- Run `bash reproduce.sh --configured` with Lean 4.12.0 on PATH and Mathlib v4.12.0 plus its dependencies on LEAN_PATH. This was tested with a fresh local output directory. It compiles the files in dependency order, treats warnings as errors and compares #print axioms logs to the archive. No local build artifacts are required.
- Alternatively `bash reproduce.sh --lake` requests a fresh environment using elan, Git, Lake and network access. This clean download route was not exercised.
- Run `bash build.sh` for the paper using pdflatex. Provide jmlr2e.sty locally or let the script download the hash-checked style. The private review bundle includes it.

Start at [scheduleLower](lean/Schedule.lean) and [randomizedLower](lean/Randomized.lean). Geometry, Intervals, Game, Signal and Cube supply their dependencies. Cost is separate. Information is an exact copy of stage 32, including six declarations excluded from the new count. There are 37 new declarations, 43 compiled here including the six dependencies, and 122 distinct declarations across stages 30–33. The 79 others were not rerun in this stage.

The stress tests use exact fractions and integer comparisons. None are a benchmark of the full online solver. See [results](results/tests.json) and [source records](sources.csv). The work is an internal audit with machine-checked components.
