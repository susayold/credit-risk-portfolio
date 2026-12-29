# GD29 · Hidden feedback schedules and hard prefix budgets

[Main draft](manuscript.pdf) · [TeX](manuscript.tex) · [Extended draft](extended.pdf) · [Extended TeX](extended.tex) · [Internal verdict in Vietnamese](REVIEW.md)

| GD28 or GD29 extended | GD29 main |
|---|---|
| 1–13 | 1–13 |
| 14–19, multiple resources, repair, output alphabet | Kept only in the extended version |
| 20–23 | 14–17 |

The main file has 30 pages and the extended file has 36. Both are research drafts. The [line audit](AUDIT.md) is indexed to the immutable GD28 source. [Line map](line_map.csv) · [Novelty tests](NOVELTY.md) · [Main references](references.csv) · [Extended references](extended_references.csv) · [Exact test results](results/checks.json).

Run from this directory using Python 3.12 with its standard library and GNU core utilities. The parent directory must contain stage 28. The optional full replay also checks the prior experiments, excluding machine-dependent timings.

~~~bash
bash reproduce.sh
bash reproduce.sh --parent
bash build.sh
~~~

The build uses pdfLaTeX and the pinned JMLR style file. Place jmlr2e.sty beside the source for offline use. To rebuild the extended version copy extended.tex to manuscript.tex in a clean temporary directory with build.sh and the same style. The private submission kit and third-party paper PDFs are excluded from this public folder. Paths in the checks are synthetic. No credit records or personal data were used in GD29.
