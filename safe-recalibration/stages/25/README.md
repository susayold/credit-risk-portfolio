# Stage 25 — Adaptive rounding and hidden-release pacing

[Paper](manuscript.pdf) · [Review in Vietnamese](REVIEW.md) · [Proof audit](AUDIT.md) · [Timing](measurements/summary.csv) · [New streams](results/holdout_summary.csv)

Use the complete research branch on Linux with Python 3.12 and GNU core utilities. No extra Python packages are needed. From the safe-recalibration directory run

```bash
python verify.py
bash stages/25/reproduce.sh
```

This checks the archived inputs and rebuilds deterministic tests and summary tables. To measure again, enter stages/25 and run python -B benchmark.py collect fresh-timing in a new directory. Fresh timing uses 168 processes, with alternating policy order. Floating point diagnostics can depend on the platform. The PDF rebuild uses bash build.sh, pdfLaTeX and the pinned JMLR style file.

| Code | Purpose |
|---|---|
| policy.py | Fixed and anytime GD25 variants. The default uses an adaptive midpoint and carries a signed integer residual. |
| boundary.py | Cash gate witness, adverse ties and negative controls |
| pacing.py | Algorithm 3 with virtual events and multiple resources, before raw proposal repair |
| entropy.py | Event inequalities of the modified entropy argument, using external weight paths |
| benchmark.py, paired.py | 84 archived input pairs with fresh GD24 and GD25 timings and historical GD22 regret |
| study.py | Four variants on 256 synthetic streams, including static rounding ablations |
| protocol.md | Pre-measurement design and parent version |
| references.csv | Manuscript references and PDF checksums |

Instantiate BitPolicy(K,h,e,N) or BitAnytime(K,h,e) and call update(advice, releases) where releases are zero-indexed pairs of issue and outcome. Supply feasible expert policies and true indexed labels. Use exact rational inputs. The analytical pacing constructions are separate from the benchmark policy. No private loan records or third-party paper PDFs are included.
