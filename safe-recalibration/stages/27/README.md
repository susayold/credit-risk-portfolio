# Stage 27 · Delayed events, fixed-scale failure and anytime correction

[Paper](manuscript.pdf) · [LaTeX](manuscript.tex) · [Technical audit](AUDIT.md) · [Nhận xét tiếng Việt](REVIEW.md) · [Summary](measurements/summary.csv) · [Block formulas](results/square.csv)

Proposition 20 survives the attempted falsification. Proposition 21 gives a linear-regret family if its movement term is omitted. Theorem 22 changes the update and absorbs movement on arbitrary hidden schedules. It gives one scalar resource plus slack, with one balance per expert, stored pending feedback and a separate original-unit safety test. It is not a constant-memory policy.

## Reproduction

Keep sibling folders 25 and 26. On Linux with CPython 3.12.16 and the standard library, from this folder run

~~~bash
bash reproduce.sh
bash build.sh
~~~

The first command verifies frozen inputs, SHA256SUMS, deterministic checks, action hashes, non-timing fields and summaries computed from archived times. It uses fresh temporary output. Strict floating-point digests may differ with platform or libm. The optional second command uses pdflatex and fetches the pinned style if absent. To record new timings in a new directory use

~~~bash
python -B run.py collect /tmp/gd27-fresh
~~~

## Data and controllers

* protocol.md and protocol.sha256 document the local design and frozen dependencies. This is internal tracking without an external timestamp. All data are synthetic.
* event27.py imports the GD26 cash guard and replay. Call Epoch(K,h,m) or Anchored(K,h,m), then update(advice, releases) with pairs of zero-based item index and outcome. Use integers or fractions. complete is an audit-only flush after every original decision is frozen.
* legacy is GD26 single with known T. epoch doubles event horizons and resets virtual ledgers only. anchor uses inclusive pending intervals and a record-adjusted binary price. entropy is the earlier GD26 modified issue-clock rule. Only legacy gets T. The remaining algorithms still know h. gap reports an L1 fixed-point residual for legacy and epoch, and the maximum scaled simplex gap for anchor and entropy. Dstar is left blank for the issue-clock comparator.
* run.py rotates order over 72 GD26 scenarios plus five batched paths. The GD26 panel has K=4, m=3 and h equal to the square root of T. Each horizon has six seeds with four schedules reusing the same advice and outcomes. Measurements sum wall time for updates, excluding initialization, input generation and audit tails. Results describe this implementation and host.
* replay.py compares all action digests and the 144 overlapping GD26 runs. audit.py independently reconstructs inclusive intervals, balances, price terms and optimality equations along emitted trajectories. See results/audit.json and results/replay.json. In results/square.csv empty execution fields identify analytical rows only.
