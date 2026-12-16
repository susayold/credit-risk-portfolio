"""Verify the public numerical chain without fitting the private model."""

import json, csv, math, os
from pathlib import Path
from openpyxl import load_workbook
from pypdf import PdfReader
from build import build, reconcile

root = Path(__file__).parent.resolve()
os.chdir(root)
build(None, True)
d = json.loads(Path("evidence/receipt.json").read_text())
bad = json.loads(json.dumps(d["tests"]["2021Q2"]))
bad["bands"][0][3] += 1
try:
    reconcile(bad)
except AssertionError:
    pass
else:
    raise AssertionError("Bad band passed")
book = load_workbook("evidence/CreditParam.xlsx", data_only=True)
for sheet in book:
    assert not any(c.data_type == "e" for row in sheet for c in row), sheet.title


def check(s, k, v):
    x = book[s][k].value
    assert x is not None and math.isclose(x, v, rel_tol=1e-8, abs_tol=1e-7), (
        s,
        k,
        x,
        v,
    )


for i, (q, t) in enumerate(d["tests"].items()):
    a, b = t["original"], t["updated"]
    n = k = 0
    for j, (_, size, hits, adj, raw) in enumerate(reversed(t["bands"]), 5):
        n += size
        k += hits
        for col, v in [
            ("D", n),
            ("E", k),
            ("F", k / b["events"]),
            ("K", raw),
            ("L", adj),
        ]:
            check(q[-2:], col + str(j), v)
        if n <= 100000:
            sel = (n, k)
    col = "DE"[i]
    for row, v in [
        (5, sel[0]),
        (6, sel[1]),
        (8, sel[1] / b["events"]),
        (10, 2 * sel[0]),
    ]:
        check("Review", col + str(row), v)
    check(
        "Backtest",
        "I" + str(8 + 2 * i),
        1 - abs(b["expected"] - b["events"]) / abs(a["expected"] - a["events"]),
    )
    for j, r in enumerate([a, b]):
        check("Backtest", "G" + str(7 + 2 * i + j), r["oe"])
check("Backtest", "G6", d["history"]["2020Q1"]["oe"])
assert load_workbook("evidence/CreditParam.xlsx")["Review"]["D5"].data_type == "f"
for name, pages in [("Decision-Memo", 1), ("Validation-Report", 2)]:
    pdf = PdfReader("evidence/" + name + ".pdf")
    text = " ".join(p.extract_text() for p in pdf.pages)
    assert len(pdf.pages) == pages and d["pin"][:7] in text and "68,636" in text
    assert f"{d['tests']['2021Q4']['updated']['oe']:.3f}" in text
assert len(list(csv.DictReader(open("evidence/bands.csv")))) == 20
print("Verified pinned input, 20 bands, altered fixture rejection, workbook and PDFs")
