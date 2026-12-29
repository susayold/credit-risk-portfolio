# GD21 · One-bit proposal repair under hidden schedules

[Paper](manuscript.pdf) · [LaTeX](manuscript.tex) · [Audit of 16 results](AUDIT.md) · [Vietnamese report and literature comparison](REVIEW.md) · [Source inventory](references.csv)

A deterministic binary policy with current action b extends by playing max(0,v+b−m) and returning only the sign bit of a strictly negative gain at the indexed release. This comparison is pathwise and works across exogenous schedules. Computing the optimal binary policy for an arbitrary schedule can still be exponential. The expert-regret and proposal-repair benchmarks differ.

### Reproduction

From the research root run `bash stages/21/reproduce.sh` with Python 3.11 or later on Linux. Use normal Python with assertions enabled. This stage uses only the standard library, sha256sum and cmp. It reads the GD20 manuscript and LP summary. The previous stages have separate requirements. To compile use `bash stages/21/build.sh` with pdflatex and a local copy of the JMLR style or network access for the pinned style hash. The script writes a separate rebuilt PDF. Timing tables were not remeasured.

* [falsify.py](falsify.py) builds both simulations from scratch. It checks the old product-law proof at horizons one to four and the deterministic map at one to five. The six input pairs use six integer units per credit. Bit paths and all release events are indexed from zero. The release index n means censored. Three local controls reject improper implementations. A fourth rejects an unsupported generalization to arbitrary concave Lipschitz rewards. [Counts](results/falsify.json)
* [bellman.py](bellman.py) uses no LP package. The old CSV enters only after all 30 values are computed. Read [exact values](results/bellman.csv).
* [price.py](price.py) is a supplementary check added after the plan. It executes a projected-ascent specialization for T=9, with b=2m/(2+price) on plays. It checks the dynamic comparison and pointwise upper bound on every path by rational operations. [Numerical display of worst costs](results/price.csv)

### Eliminating the Bellman action

Let w include current income. Write the previous value as a maximum of lines s w + c with nonpositive slopes. At the next step each good line is g(w)−b with g(w)=m+t(w+1)+v for an old line (t,v). Each bad line is s(w+1)+c−m+(1−s)b. To have value at most R requires

    max(0, max_g(g(w)−R)) ≤ b ≤ min(m,w,min_(s,c)(R+m−s(w+1)−c)/(1−s)).

The bounds from zero against the bad lines are redundant since the good envelope at zero action dominates the bad envelope there. Pair every g(w)−R with the upper bounds. The new value is the maximum of g(w)−m, g(w)−w and ((1−s)g(w)+s(w+1)+c−m)/(2−s) over the indicated lines. Every new slope is nonpositive. Start at the zero line, remove dominated lines on w≥0, and evaluate at w=1. This is a finite check for one-step delays only. No polynomial bound on the number of pieces is asserted.

### Scope

Internal, AI-assisted review. No external referee, journal submission, or new credit-data validation. [Plan](protocol.md) · [Source and output checksums](SHA256SUMS). The numerical comparison against the GD20 CSV uses that stage's original binary values. Its LP proof is separate from the tests here.
