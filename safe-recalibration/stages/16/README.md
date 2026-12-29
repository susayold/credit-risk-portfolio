# Stage 16 · Minimax prediction with hidden feedback schedules

[32-page preprint](manuscript.pdf) · [Source](manuscript.tex) · [Vietnamese review](REVIEW.md) · [Audit outputs](results)

Theorem 2 proposes a uniform joint rate, with a prior-dependent response followed by convex minimax and compactness. It does not supply a polynomial-time prior-free implementation. The local result from stage 15 is now Theorem 8. Proposition 20 gives a sufficient factor-two test and rules out a whole family of cutoff policies. The general binary price question is open.

## Reproduce

From safe-recalibration, use Python 3.12 and the pinned versions in stages/16/requirements.txt. Run `bash stages/16/reproduce.sh` and `python verify.py`. Assertions must be enabled. No network is required for the numerical checks. The environment used Linux x86-64 with NumPy 2.3.5 and SciPy 1.17.0. Tiny differences across LP solvers are possible.

* posterior.py groups exogenous histories exactly. Each row in prior.csv is a finite prior. Columns give horizon, initial full expert capacity, action excess, release pattern, expected stopped squared increments, expected total absolute fee bias and posterior distance. Patterns 0–5 are immediate, current-bit dependent, four-issue blocks, all censored, future-dependent and mixed. A row is a check of proof identities, not a minimax estimate.
* attack.py calls the stage 15 policy and the stage 13 solver, and reconstructs the ledger without their internal state. Its experts need not be feasible in these stronger implementation tests. It also tests the lower construction separately.
* finite.py solves finite-input minimax LPs and replays the resulting policy. The union game ties decisions across identical histories. A zero value on a restricted input set is not a zero lower bound for the full game.
* price.py checks the pathwise overlap bound and a cutoff obstruction. The column rigorous_ratio_lower in price.csv concerns one particular policy. all_cutoffs.csv covers the two-case family in Proposition 20. The union of two certificate tests must not be assumed achievable by choosing a cutoff after observing the schedule.
* protocol.md and protocol.sha256 record the development order and dependencies. The finite LP check was added after the initial protocol. The first typesetting attempt lacked a local Courier font map. The archived version uses embedded fonts and the official JMLR preprint style. No mathematical test failure was observed.

## Manuscript

Run `bash stages/16/build.sh` with a standard TeX Live installation, Times fonts, natbib, booktabs, hyperref, AMS fonts and sha256sum. The script uses a local jmlr2e.sty if present or downloads the [official style](https://github.com/JmlrOrg/jmlr-style-file) with curl and verifies its SHA-256. If upstream changes, use the archived style version with that hash. It writes manuscript-rebuilt.pdf separately. Timestamps and LaTeX versions affect binary hashes. The author block is intentionally a preprint placeholder. The draft has not been submitted.

The references list is inherited from stage 15. No new paper PDF was required in this stage. Third-party papers remain in the private reading archive. The public repository supplies URLs, locations consulted and checksums. The new JMLR formatting source is a style file, not a paper.
