"""Build English decision memo and validation notes from the release snapshot."""

import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
data = json.loads(
    (ROOT / "snapshot.js").read_text(encoding="utf-8").split("=", 1)[1].strip()[:-1]
)
a, b = data["tests"].values()
h = data["history"]


def scope(t, i):
    x = t["bands"][-i:] if i else []
    n = sum(r[1] for r in x)
    k = sum(r[2] for r in x)
    return n, k, k / t["updated"]["events"]


def budget(t):
    return scope(t, max(i for i in range(11) if scope(t, i)[0] <= 100000))


def table(headers, rows):
    return (
        "<table><tr>"
        + "".join("<th>" + s + "</th>" for s in headers.split("|"))
        + "</tr>"
        + "".join(
            "<tr>" + "".join(f"<td>{s}</td>" for s in row) + "</tr>" for row in rows
        )
        + "</table>"
    )


def pg(label, title, body, no):
    return f"""<article><header>CreditParam &nbsp; / &nbsp; Mortgage research <span>{label}</span></header>
    <h1>{title}</h1>{body}
    <footer>Nguyễn Phạm Khôi Nguyên &nbsp; · &nbsp; Model {data['pin'][:7]} &nbsp; · &nbsp; <a href="https://susayold.github.io/credit-risk-portfolio/creditparam/evidence/receipt.json">Receipt {data['run']}</a> &nbsp; · &nbsp; <a href="https://zenodo.org/records/8401978">Mushava &amp; Murray · CC BY 4.0</a><span>{no}</span></footer></article>"""


def review(t, q):
    n, k, r = scope(t, 1)
    files, events, capture = budget(t)
    return [q, f"{n:,}", f"{r:.2%}", f"{files:,}", f"{events:,}", f"{capture:.2%}"]


def results(t, name):
    x = t[name]
    return [
        name.title(),
        f"{x['events']:,}",
        f"{x['expected']:,.2f}",
        f"{x['oe']:.3f}",
        f"{x['auc']:.4f}",
        f"{x['ks']:.4f}",
        f"{x['brier']:.7f}",
    ]


def adjusted(t):
    return "reduced" if t["reduction"] > 0 else "increased"


n, k, r = scope(a, 1)
m, j, z = scope(a, 2)
comparison = table(
    "Vintage|Band 10 files|Capture|≤100k files|D3+ in scope|Capture",
    [review(a, "2021 Q2"), review(b, "2021 Q4")],
)
memo = pg(
    "Decision memo    /    16 Dec 2026",
    "Hold deployment. Test review capacity.",
    f"""
<div class="lead">US mortgages &nbsp; / &nbsp; Screen for three or more missed payments (D3+). Keep the four-month model in shadow evaluation. Do not use these estimates for automated action.</div>
<h2>01 &nbsp; Where to focus a limited review budget</h2>
<p>On the Q2 2021 evaluation sample, the highest score band contains <b>{k:,} of {a['updated']['events']:,} events</b> in just {n/a['updated']['n']:.2%} of files. Its event rate is {r*a['updated']['n']/n:.2f} times the portfolio average. Use whole bands only. Capacity is fixed at 100,000 files per vintage.</p>
{comparison}
<p>The two capture columns compare a frozen score threshold with a fixed staffing limit. In Q2, adding band 9 would require {m-n:,} more reviews for {j-k} more events. At USD 2 per review this is USD {(m-n)*2/(j-k):,.2f} per additional event in scope.</p>
<h2>02 &nbsp; Can the estimated probabilities be used?</h2>
<p>The intercept adjustment {adjusted(a)} absolute count error by {abs(a['reduction']):.1%} in Q2. In Q4 it {adjusted(b)} error by {abs(b['reduction']):.1%}. Adjusted observed-to-expected ratios were {a['updated']['oe']:.3f} and {b['updated']['oe']:.3f}. An intercept shift leaves ranking unchanged.</p>
<p>Separately, the 12-month first-D3 model forecast {h['2020Q1']['expected']:,.0f} events against {h['2020Q1']['d3']:,} observed in Q1 2020. Stop deployment. The four-month study uses a different label and cannot resolve that failure.</p>
<h2>03 &nbsp; Decision and next evidence</h2>
<p>Check calibration across more mature vintages and measure intervention effects in a controlled pilot before considering operational use. Each loan counts as one file. At five minutes and USD 2 each, Q2 band 10 costs USD {n*2:,} and {n*5/60:,.1f} staff hours.</p>
<aside>Retrospective scenario. Coverage counts historical events in selected files. It does not measure events prevented, financial savings, regulatory default or performance at a Vietnamese bank.</aside>""",
    "1 / 1",
)
validation = pg(
    "Validation report    /    16 Dec 2026",
    "Forecast errors across two horizons",
    f"""
<h2>01 &nbsp; First D3+ within 12 months</h2>
{table("Vintage|Known|D3+|Expected|O/E|AUC|Brier|Baseline",[[q,f"{t['known']:,}",f"{t['d3']:,}",f"{t['expected']:,.1f}",f"{t['oe']:.3f}",f"{t['auc']:.4f}",f"{t['brier']:.6f}",f"{t['baseline']:.6f}"] for q,t in h.items()])}
<p>Rate, balance and arrears define risk groups. Payoffs compete with first D3+. The model underestimates payoffs and has worse Brier scores than the common-rate baseline in both vintages. One unresolved outcome is excluded per vintage. First D3+ takes priority in exit ties.</p>
<h2>02 &nbsp; Separate four-month logistic model</h2>
<p>Fit on Q2 2020. Shift the intercept by {data['shift']:.5f} using Q4 2020. Keep age, rate, log balance and arrears coefficients fixed. The event can repeat and exit takes priority in ties. Inputs are observed at the landmark.</p>
"""
    + "".join(
        f"""<h3>{q} &nbsp; / &nbsp; {t['updated']['n']:,} known outcomes &nbsp; / &nbsp; PSI {t['psi']:.4f}</h3>"""
        + table(
            "Model|D3+|Expected|O/E|AUC|KS|Brier",
            [results(t, name) for name in ["original", "updated"]],
        )
        for q, t in data["tests"].items()
    )
    + f"""
<p>Q2 band 1 has {a['bands'][0][2]} events versus {a['bands'][0][3]:.2f} adjusted expected. An aggregate correction can still leave local errors. Compare bands and Wilson intervals in the companion CSV.</p>
<aside>O/E = observed events divided by summed probabilities. Error reduction compares absolute count differences using full precision. Brier is mean squared probability error. Lower is better.</aside>""",
    "1 / 2",
)
validation += pg(
    "Validation report    /    Reproducibility",
    "Cohort controls and decision limits",
    f"""
<div class="lead">Protocol {data['protocol']} fixed the model recipe, sample, score cutoffs and review rules before the Q4 challenge. The hosted job replicated Q2 before scoring the later vintage.</div>
<h2>01 &nbsp; Landmark eligibility and missing labels</h2>
{table("Vintage|As of|Age 0–24|D0–D2|Bal. &gt; 0|Rate known|Unknown|Known",[[q,str(x["anchor"]),*[f"{n:,}" for n in x["gates"]],x["missing"],f"{x['known']:,}"] for q,x in data["audit"].items()])}
<p>Read from left to right. The first four counts are successive filters. An observed D3+ or exit resolves an incomplete window. Otherwise all four reports must be known. Ages refer to months. Identifiers are disjoint across samples at loan level only.</p>
{table("Vintage|Label window|Observed D3+|Rate if missing = 0|Rate if missing = 1",[[q,str(x["reports"][0][0])+" – "+str(x["reports"][-1][0]),f"{x['events']:,}",f"{x['events']/x['eligible']:.5%}",f"{(x['events']+x['missing'])/x['eligible']:.5%}"] for q,x in data["audit"].items()])}
<h2>02 &nbsp; Score concentration and review capacity</h2>
{comparison}
<p>Thresholds are deciles of the training logit. Later bands can differ in size. The simulator excludes partial bands because ordering within bands is unavailable. PSI compares score distributions against training using half-count smoothing.</p>
<h2>03 &nbsp; What remains uncertain</h2>
<p>Wilson intervals assume independent loans and ignore parameter uncertainty, shared borrowers and common shocks. Additional time samples and local review outcomes are required. A retrospective temporal test in one US archive cannot establish portability.</p>
<aside>Only aggregates are published. Source archive verified by SHA-256. See the aggregate receipt and protocol for eligibility, reproduction and limitations.</aside>""",
    "2 / 2",
)
css = """@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;font:14.3px/1.48 'Segoe UI',Arial,sans-serif;color:#163250}
article{width:210mm;height:297mm;position:relative;padding:12mm 14mm;break-after:page}
article:last-child{break-after:auto}article:first-child{font-size:15.5px;line-height:1.57}article+article{font-size:13.6px;line-height:1.4}article+article td,article+article th{padding:6px 3px;font-size:11.7px}
header,footer{font-size:12px;color:#486482;font-weight:600}
header{border-bottom:2px solid #1e56ae;padding-bottom:11px;text-transform:uppercase;letter-spacing:1px}
footer{position:absolute;bottom:10mm;left:14mm;right:14mm;border-top:1px solid #bccfdd;padding-top:10px;font-size:10.4px}
span{float:right}a{color:#224eb1}h1{font-size:29px;letter-spacing:-.8px;line-height:1.2;margin:18px 0}
h2{font-size:18px;color:#0a7065;margin:18px 0 8px}h3{font-size:14px}
p{margin:10px 0}aside,.lead{background:#ebf3ff;padding:13px 16px;border-left:4px solid #2658ba}
aside{background:#e9f6f1;border-color:#087869;font-size:13px;margin-top:14px}
table{width:100%;border-collapse:collapse;font-size:12.4px;font-variant-numeric:tabular-nums}
td,th{text-align:right;padding:7px 5px;border-bottom:1px solid #d7e3ed}
td:first-child,th:first-child{text-align:left}
th{background:#133253;color:#fff}tr:nth-child(odd){background:#f2f6fa}"""
with sync_playwright() as w:
    browser = w.chromium.launch(channel="msedge" if sys.platform == "win32" else None)
    page = browser.new_page()
    for name, doc in [("Decision-Memo", memo), ("Validation-Report", validation)]:
        page.set_content("<meta charset='utf-8'><style>" + css + "</style>" + doc)
        gaps = page.locator("article").evaluate_all(
            "els=>els.map(a=>a.lastElementChild.getBoundingClientRect().top-a.lastElementChild.previousElementSibling.getBoundingClientRect().bottom)"
        )
        print(name, gaps)
        assert min(gaps) > 5
        page.pdf(
            path=ROOT / "evidence" / (name + ".pdf"),
            prefer_css_page_size=True,
            print_background=True,
        )
    browser.close()
