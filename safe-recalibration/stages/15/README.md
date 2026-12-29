# Stage 15 · A shrinking action excess and hidden schedules

[English draft](manuscript.pdf) · [TeX](manuscript.tex) · [Vietnamese review](REVIEW.md) · [Results](results/checks.json)

Theorem 6 gives the local minimax rate for h ≥ εT. Lemma 7 is implemented in near.py. Theorem 11 proposes a strict general improvement below π. Proposition 15 gives the much more informative factor two only for partitions. Internal research draft, pending outside proof review.

## Reproduce

From safe-recalibration run `bash stages/15/reproduce.sh` under Python 3.12 with the pinned environment. It uses the solver from stage 13 and verifies protocol.sha256 first. Run `python verify.py` at the research root to verify archived bytes. Compile separately using `bash stages/15/build.sh` with pdfLaTeX. PDF timestamps and toolchains can change the binary hash. Build in a copy.

Call Near(K,m).update(advice, arrivals) at each issue. Each arrival is an original zero-based issue ID and its outcome. The returned tuple contains the action, play flag, unscaled mixture and dual price. The implementation uses floating point and assumes 2 ≤ m ≤ 3. The theorem uses real arithmetic.

* results/scales.csv contains symbolic evaluations of rate terms, not simulated regrets.
* results/replay.csv uses patterns 0 through 3 for one-step, batches of ten, random and fully censored feedback. Advice is arbitrary for the upper-policy check. Prefix regret is the unscaled dual comparator statistic.
* results/dyadic.csv compares fair coupled and decoupled sums on 80 finite trees. results/checks.json contains the exact rational bound and test counts.
* protocol.md records timing. During development the tree check was revised to retain stopped prefixes at switches instead of deleting whole crossing intervals. Both runs passed. The final version tests the actual stopped quantity. No failed mathematical assertion. An initial misplaced LaTeX environment was corrected before release.
* references.csv lists private paper filenames, targeted sections, source links and hashes. Redistribution of third-party PDFs is excluded. Earlier datasets and certificates stay in their original folders.
