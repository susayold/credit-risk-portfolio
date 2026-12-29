# Stage 28 · Rational correction with pending labels

[Article](manuscript.pdf) · [LaTeX](manuscript.tex) · [Proof audit](AUDIT.md) · [Vietnamese internal review](REVIEW.md) · [Primary panel](measurements/summary.csv) · [Integer accumulation](measurements/fused.csv)

Theorem 23 is a rational variant of the event correction from Theorem 22. It changes the objective, rounding and solver. The regret order is preserved. The algorithm maintains indexed pending labels and a separate cash clock. The term "one resource" does not mean constant space.

## Run

Keep the sibling stages 25 to 27. In this directory use CPython 3.12.16 on Linux, standard library only.

~~~bash
bash reproduce.sh --quick
bash reproduce.sh
bash build.sh
~~~

Quick checks recalculate both audit files, verify the archived action comparisons, summarize existing timings and check file hashes. Full checks also repeat the 126 primary trials and 18 secondary pairs. Allow several minutes. Time fields are machine dependent. Exact digests of the old floating-point method can differ with the platform. The optional PDF build needs pdfLaTeX and fetches the pinned style if it is absent. For new times in empty directories use

~~~bash
python -B panel.py collect /tmp/new-primary
python -B compare.py /tmp/new-secondary
~~~

## Policy

~~~python
from fractions import Fraction
from fused import Fused
a = Fused(K=2, h=4, m=3)
y1 = a.update([0, 1], [])
y2 = a.update([1, 0], [(0, Fraction(2, 7))])
~~~

The caller supplies feasible expert rows, exact integers or fractions, and pairs of zero-based issue indices with newly available outcomes. No future calendar or horizon is passed. The action is a Fraction. Do not disable assertions. Rational in exact.py implements the grouped queue by default and the direct reference scan when fast=False. Fused uses the same queue and evaluates the correction gradient with integer numerators. All three rational implementations execute the same decision rule.

## Reading the measurements

* protocol.md and protocol.sha256 give the initial design and source digests. This is an internal record without external preregistration. The follow-up integer kernel was developed after observing the primary timing panel.
* measurements/runs.csv includes 42 synthetic paths with three variants per path. The 36 common paths use seeds 2801–2803 and next, batch, hidden and censored schedules from the GD26 generator. The remaining six use seed 2804 at three lengths with no arrivals or lag T/2. Within a seed the inputs are correlated. K=4, m=3, h=floor(sqrt(T)). No real credit data enter the tests.
* Each ns field sums the update calls only. The input and action hashes use the exact sequence representation. The sweeps count inner model solves. Visits count emitted groups for the queue, including both clocks, or examined pending items for the scan. These are different units. The terms column counts simplex correction contributions actually evaluated. Changes count processed live heap thresholds. state_bits samples the largest numerator or denominator length among weights, price, action, ledger, scores, balance and record at issue endpoints. It excludes solver intermediates. Empty fields are inapplicable.
* measurements/fused.csv alternates execution order on 18 pairs and verifies both against the primary queue digests. The ratio is queue time divided by fused time. Use only within-pair comparisons. These observations include ordinary shared-host variability.
* audit.py checks interval projection, scalar potential bounds, exact ungrouped gradients, threshold ties, rounded projection and adversarial tie orders. stress.py checks the active cash solver and secondary records. The GD27 checks remain runnable with bash ../27/reproduce.sh.
