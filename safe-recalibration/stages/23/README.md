# Stage 23 — Positive proposals and rational arithmetic

[Preprint](manuscript.pdf) · [Vietnamese review](REVIEW.md) · [Technical audit](AUDIT.md) · [Benchmark](measurements/summary.csv) · [Protocol](protocol.md)

The manuscript keeps Proposition 17 and adds Theorem 18 for a single constructed family. Theorem 13 concerns polynomial bit complexity of the expert policy. It does not claim efficient implementation of the adversarial Hedge source. The benchmark compares the GD19 policy retained through GD21 with the GD22 policy. All data generated at this stage are synthetic. No third-party paper PDFs or private author information are included.

From this directory in the complete archive, on Linux with Python 3.12 and GNU core utilities, run

```bash
bash reproduce.sh
python -B benchmark.py collect fresh-measurements
```

The first command verifies checksums, recomputes event and source diagnostics, checks widths and the reduced-scale experiment, and reconstructs the paired summary from recorded runs. The optional second command reruns 168 fresh processes and requires a new output path. Timings and memory depend on the machine. Keep the archived measurements unchanged. The deterministic comparisons assume the same Python version and floating point environment. No third-party Python packages are needed. To rebuild the PDF run bash build.sh with pdfLaTeX and either network access or the pinned jmlr2e.sty in this directory.

| File | Role |
|---|---|
| repair.py | Two source recurrences, finite walk check, prior and sample decoder |
| potential.py | Exact event identity and a below-threshold counterexample |
| precision.py | Denominator divisibility and selected integer lengths |
| benchmark.py | Frozen protocol for matched policy runs |
| reduced.py | Exploratory sensitivity to the intermediate factor, excluded from timing |
| results/ | Data from the four mathematical diagnostics |
| measurements/ | Per-trial timing, system and summary |
| references.csv | 22 manuscript citations with locators and checksums |

The research archive is a preprint with internal tests. No journal submission or external review is represented.
