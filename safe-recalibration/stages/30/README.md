# Stage 30 · Formal checks and submission candidate

[Concise PDF](manuscript.pdf) · [TeX](manuscript.tex) · [Extended PDF](extended.pdf) · [Extended TeX](extended.tex) · [Proof audit](AUDIT.md) · [Vietnamese assessment](REVIEW.md) · [Prior novelty screen](NOVELTY.md)

The concise paper retains the GD29 numbering. The earlier event correction theorem numbered 23 is 17 here. The proof audit addresses Lemmas 7 and 9 and Theorems 2, 10 and 13. [Lean code](lean/Audit.lean) · [Axiom inventory](results/lean.txt) · [Tests](checks.py) · [Results](results/checks.json) · [Cash example](results/cash_control.csv).

## Formal scope

| Result | Declarations | Target |
|---|---|---|
| Lemma 7 | sameSide, sameBound, crossingBound, parityStep, parityCombine, telescope, unsaturated, saturated | Remainders and conditional telescoping |
| Lemma 9 | abel, discard, quadCharge, tailPenalty, discardSum, prefixState, releasedBound | Finite sums and output boundary |
| Theorem 2 | stoppedSquare, stoppedCover, clipLoss, overflowLoss, forecast | Pathwise identities and clipping |
| Theorem 10 | tangentIdentity, tangentSign, priceError, nonnegativeGain, negativeGain | Intermediate potential and conversion |
| Theorem 13 | meshUnit, pairProgress, certUpper, lineAscent, rootBracket | Numerical margins and progress |

All 30 declarations were compiled using Lean 4.12.0 and Mathlib v4.12.0 with warnings treated as errors. The standard axioms reported by the kernel are propext, Classical.choice and Quot.sound. These results have explicit hypotheses. None states the whole minimax theorem. See the audit for the unformalized steps.

## Reproduction

Use Python 3.12 with standard library, Bash and GNU coreutils. From this directory run one of these commands.

~~~bash
bash reproduce.sh
bash reproduce.sh --configured
bash reproduce.sh --lean
~~~

The first checks hashes, the stored inventory and new exact computations. Only the latter two actually compile the Lean proofs. The configured path was used in this study with the pinned compiler and Mathlib dependencies on LEAN_PATH. The optional Lake path is provided for a fresh networked environment with elan, git, curl and tar. It runs in a temporary directory and needs access to Lean releases, Mathlib and its cache. The bootstrap route was not used to produce the reported results. Build the manuscript with bash build.sh and pdfLaTeX. The private kit includes the pinned style for offline building. To rebuild the extended text in a clean directory, copy extended.tex as manuscript.tex with build.sh and the same style.

The 31-page paper and 37-page extended text are public research drafts. No external referee or journal submission is recorded. Third-party papers and the private submission checklist are excluded. The cited literature inventory and novelty comparison carry forward GD29.
