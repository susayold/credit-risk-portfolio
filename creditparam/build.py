"""Create public aggregates from the pinned model checkout. No raw records."""

import csv, hashlib, json, math, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PIN = "34312e263bd808971caf3759241a8ecb4b2c8176"


def reconcile(t):
    a, b = t["original"], t["updated"]
    rows = t["bands"]
    assert len(rows) == 10
    assert sum(r[1] for r in rows) == a["n"] == b["n"]
    assert sum(r[2] for r in rows) == a["events"] == b["events"]
    for m, col in [(a, 4), (b, 3)]:
        assert abs(sum(r[col] for r in rows) - m["expected"]) < 1e-6
        assert abs(m["oe"] - m["events"] / m["expected"]) < 1e-7
    for k in ["auc", "ks"]:
        assert abs(a[k] - b[k]) < 1e-8
    old = abs(a["events"] - a["expected"])
    t["reduction"] = 1 - abs(b["events"] - b["expected"]) / old if old else None
    t["wilson"] = []
    for _, n, k, *rest in rows:
        if not n:
            t["wilson"].append([None, None])
            continue
        z = 1.95996398454
        p = k / n
        f = 1 + z * z / n
        centre = (p + z * z / (2 * n)) / f
        delta = z * math.sqrt((p * (1 - p) + z * z / (4 * n)) / n) / f
        t["wilson"].append([centre - delta, centre + delta])


def build(root, check):
    def gather(root):
        files = {}

        def read(name):
            raw = (root / name).read_bytes().replace(b"\r\n", b"\n")
            files[name] = hashlib.sha256(raw).hexdigest()
            return json.loads(raw.decode("utf-8-sig"))

        h = read("historical_results.json")["metrics"]
        s = read("sensitivity.json")
        m = read("measures.json")
        d = read("temporal.json")
        assert d["protocol"] == "a67f4ff" and m["sha"] == d["sha"]
        d.update(pin=PIN, files=files, history={})
        for q in ["2019Q1", "2020Q1"]:
            r = h[q]
            assert r["n"] == r["known"] + 1
            assert abs(r["oe"] - s[q]["oe"]) < 1e-8
            d["history"][q] = {**r, "interval": s[q]["interval"]}
        assert h["2020Q1"]["d3"] == 16197 and round(h["2020Q1"]["expected"]) == 867
        return {
            k: d[k]
            for k in (
                "protocol",
                "sha",
                "audit",
                "tests",
                "run",
                "shift",
                "pin",
                "files",
                "history",
            )
        }

    path = HERE / "evidence" / "receipt.json"
    if root:
        rev = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=root, text=True
        ).strip()
        assert rev == PIN
        d = gather(root)
        if check:
            assert d == json.loads(path.read_text())
        else:
            path.write_text(
                json.dumps(d, indent=2, allow_nan=False) + "\n", encoding="utf-8"
            )
    else:
        raw = path.read_bytes().replace(b"\r\n", b"\n")
        assert hashlib.sha256(raw).hexdigest() == "d025757227aac222555fbf05b795903e0c94638f09f06a85d815a677cc7a9099"
        d = json.loads(raw)
        assert d["pin"] == PIN
    h = d["history"]
    assert round(h["2020Q1"]["expected"]) == 867 and h["2020Q1"]["d3"] == 16197
    cov = []
    for q, t in d["tests"].items():
        reconcile(t)
        a = d["audit"][q]
        assert a["known"] == t["updated"]["n"] and a["events"] == t["updated"]["events"]
        assert len(a["reports"]) == 4 and a["gates"][-1] == a["known"] + a["missing"]
        n = k = 0
        for i, row in enumerate(reversed(t["bands"])):
            _, size, hits, adj, raw = row
            n += size
            k += hits
            cov.append(
                [
                    q,
                    10 - i,
                    size,
                    hits,
                    raw,
                    adj,
                    *t["wilson"][9 - i],
                    n,
                    k,
                    n / a["known"],
                    k / a["events"],
                    k / n,
                    k / n * a["known"] / a["events"],
                ]
            )
    t = d["tests"]["2021Q2"]
    if root:
        m = json.loads((root / "measures.json").read_text())
        for key in ["original", "updated"]:
            for k, x in m[key].items():
                assert abs(x - t[key][k]) < 1e-6
    assert round(100 * t["reduction"], 1) == 83.8 and t["updated"]["n"] == 956195

    def emit(name, body):
        p = HERE / name
        if check:
            assert p.read_text(encoding="utf-8") == body, name
        else:
            p.write_text(body, encoding="utf-8", newline="\n")

    emit(
        "snapshot.js",
        "globalThis.CP="
        + json.dumps(d, allow_nan=False, separators=(",", ":"))
        + ";\n",
    )
    import io

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(
        "vintage band loans events original adjusted wilson_low wilson_high cumulative_files cumulative_events share coverage precision lift".split()
    )
    w.writerows(cov)
    emit("evidence/bands.csv", buf.getvalue())
    print("Aggregate checks passed:", PIN)


if __name__ == "__main__":
    build(
        Path(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1] != "--check" else None,
        "--check" in sys.argv,
    )
