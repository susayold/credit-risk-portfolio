# Stage 26 · One virtual resource and entropy controllers

[Paper](manuscript.pdf) · [Source](manuscript.tex) · [Proof audit](AUDIT.md) · [Vietnamese review](REVIEW.md) · [Results](measurements/summary.csv) · [Paired comparisons](results/paired.csv)

Proposition 20 removes the extra square root of log T in the GD25 prefix certificate at h = sqrt(T) and linear total event separation. The encoding changes. Algorithm 3's prior maximization is unchanged. Original cash repair remains essential. General long delays can still have a linear movement bound.

## Reproduce

Use Linux, CPython 3.12.16, standard library, with the sibling stage 25 intact. From this directory run

~~~bash
bash reproduce.sh
bash build.sh
~~~

The first command verifies checksums, recomputes summaries from recorded times and repeats the adversarial checks and all 432 trials. Allow several minutes. A different libm or Python version can affect strict digest checks. The second command needs pdflatex and downloads the pinned style if absent. For fresh timings use a new folder, for example

~~~bash
python -B bench.py collect /tmp/gd26-new-measurements
~~~

The collector refuses to overwrite an existing runs.csv. Source inputs and plan hashes are in protocol.sha256. These are local integrity checks, without an external preregistration timestamp.

## What runs

* controllers.py exposes update(advice, releases). Releases are pairs of zero-based original indices and outcomes. Exact reservations, suffix replay and the scalar gate are shared. complete_for_audit is called **after** the final decision to evaluate unreleased gains.
* prefix and single implement the two encodings with the same Algorithm 3 conditional KL updates. The former groups equal future logits. The latter has only one resource plus slack. Both know T. entropy is the modified, horizon-free policy from Section 11.2. It uses pairwise transfers until the scaled first-order gap is at most 0.8. Numerical scores use binary64, and the issued mixture weights and scalar shrink prices are discretized with denominator 2^44. The experimental variants have no finite-bit regret theorem. rational and anytime are imported unchanged from GD25.
* bench.py generates 96 synthetic paths, running the rational anytime comparator on 48 short paths. Four calendars share advice and outcomes within a seed and horizon. The seeds are reused at longer horizons. Order rotates. wall_ns and cpu_ns sum update calls, excluding initialization, generation, censored tail and retrospective verification. raw_bad counts prefixes with unsafe unrepaired proposals. Blank raw fields denote unavailable proposals. Zero solver metrics can mean inapplicable, for instance fixedpoint_gap for entropy. max_encoded_increment tracks the unscaled transformed change only for single.
* audit.py checks ungrouped equations and adversarial cases. stress.py adds cash-price cases and paired statistics. replay.py compares the hashes of all action sequences, generated inputs and recorded non-time diagnostics. See measurements/machine.json for the original host. Timings are descriptive. No real customer records are used.
