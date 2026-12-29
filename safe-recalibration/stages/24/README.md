# Stage 24 — Grid decisions under a hard prefix budget

[Preprint](manuscript.pdf) · [Vietnamese assessment](REVIEW.md) · [Mathematical audit](AUDIT.md) · [Paired results](measurements/summary.csv)

All tests use synthetic data. Run from the complete safe-recalibration archive with Linux, GNU core utilities and Python 3.12. No extra Python packages are required.

```bash
cd stages/24
bash reproduce.sh
# Optional fresh timing in a new directory
python -B benchmark.py collect timing-new
```

The first command verifies frozen inputs, reconstructs the summary from recorded measurements and reruns deterministic tests. Fresh timing uses 168 processes in sequence. It reads the parent input and output digests and checks the 84 baseline action streams. Results depend on the execution environment. The paired median ratio is different from the ratio of medians. To rebuild the preprint use bash build.sh with pdfLaTeX and the pinned jmlr2e.sty, downloaded if absent.

| File | Purpose |
|---|---|
| policy.py | GD22 implementation with two threshold roundings, grid actions and a conservative cash ledger |
| verify_math.py | Independent scalar recurrence, coordinate inequalities and external checks on both policies |
| attack.py | Six-strategy source on binary paths and common-prior checks |
| restarts.py | Independent simplex witnesses and affine majorants |
| pacing.py | Reachable two-step trajectory for the specified Algorithm 3 encoding |
| precision.py | Repeat the 42 GD23 irregular-denominator inputs |
| benchmark.py | Frozen paired timing script |
| protocol.md | Plan and parent version |
| references.csv | Manuscript citations, locators and PDF checksums |

BitPolicy(K,h,e,N) runs a fixed-length phase and BitAnytime(K,h,e) handles restarts. Call update(advice, releases) with zero-based (issue, outcome) pairs. Use exact rational inputs. The caller must provide feasible expert advice and the correct indexed releases. Do not feed the optimistic expert fee into the learner cash account. Results and tests are for research only.
