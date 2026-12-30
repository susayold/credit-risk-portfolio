# Stage 31 · Prediction with Hidden Feedback Schedules and Hard Prefix Budgets

Research preprint, 30 December 2026. No journal submission. The working recommendation is major revision. The simulated referees are internal readings of the same paper.

- [Concise paper](manuscript.pdf) and [LaTeX](manuscript.tex) use results 1–17. [Extended version](extended.pdf) retains additional investigations. Results 14–17 of the concise version correspond to 20–23 of the extended one.
- [Vietnamese recommendation](REVIEW.md), [referee reports and responses](REFEREE.md), [formal coverage](AUDIT.md). [Prior-work audit](NOVELTY.md) is the earlier comparison carried forward from stages 29–30. No fresh systematic literature search is claimed.
- [Probability](lean/Probability.lean), [minimax](lean/Minimax.lean), [bit widths](lean/Bits.lean), [stage 30 lemmas](lean/Audit.lean). All checks are partial with respect to the paper.
- [Exact test suite](checks.py) and [results](results/checks.json). The processes in these tests isolate proof hypotheses. The solver timings in the paper come from stage 28.

## Reproduce from this directory

Run `bash reproduce.sh` on Linux with sha256sum and Python 3.12. This checks archived files, the printed dependency reports and exact synthetic regressions. It does not compile Lean.

Run `bash reproduce.sh --configured` with Lean 4.12.0 on PATH and LEAN_PATH covering Mathlib v4.12.0 and its dependencies. This was the tested compiler route. It compiles four files with warnings treated as errors, then compares the four compiler reports byte for byte. Each theorem has a corresponding #print axioms command. The checker only accepts propext, Classical.choice and Quot.sound. The theorem count includes elementary helpers.

Alternatively `bash reproduce.sh --lean` requests a clean Lake project in a temporary folder and downloads dependencies. This bootstrap route needs elan, git, the toolchain and network access. It was not tested from an empty external cache. A network failure is distinct from a proof failure.

Run `bash build.sh` with pdflatex and the JMLR style file. The script downloads and verifies the style by hash if absent. A copy is included in the private working bundle. The PDF build is separate from the Lean run. PDF timestamps may differ.

The public branch contains no private submission letter or author contact fields.
