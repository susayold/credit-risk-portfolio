# Stage 32 · Lower bounds, restarts and bit widths

1 January 2027. Based on stage 31 at cd278c2734071d961a265f64537393e49b955010.

[Preprint](manuscript.pdf) · [Source](manuscript.tex) · [Vietnamese recommendation](REVIEW.md) · [Technical review](AUDIT.md) · [Prior work](NOVELTY.md) · [Source records](sources.csv) · [Exact regressions](results/tests.json)

The additions are 24 formal helper results across four modules. The previous 61 are retained in [stage 31](../31/lean). A complete machine-checked regret or runtime theorem is still open. The manuscript retains the original Gaussian proof alongside a finite random-sign alternative.

Run from this directory on Linux with Python 3.12.

- `bash reproduce.sh` checks SHA256SUMS, verifies the inventory in the stored compiler logs and reruns exact tests.
- `bash reproduce.sh --configured` additionally compiles the four new files with Lean 4.12.0, warnings as errors, and compares dependency logs byte for byte. Requires Mathlib v4.12.0 and its dependencies on LEAN_PATH. This route was run. To rerun the earlier 61 from the repository, use `bash ../31/check_lean.sh --configured`.
- `bash reproduce.sh --lake` offers an alternate bootstrap via elan, Lake, Git and the Mathlib cache with network access. The clean network bootstrap was not tested in this environment.
- `bash build.sh` rebuilds the PDF separately using pdflatex and the pinned hash of jmlr2e.sty. Supply the style in this directory for an offline build.

The paper, original checks and reports are public. Third-party articles and the private submission letter are excluded. No submission or external review has taken place.
