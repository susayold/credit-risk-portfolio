"""Run against local build or public CV URL."""

import csv, io, os, sys, threading
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check():
    os.chdir(Path(__file__).resolve().parent.parent)
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        server = ThreadingHTTPServer(("127.0.0.1", 0), Quiet)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = "http://127.0.0.1:%d/creditparam/" % server.server_port
    with sync_playwright() as w:
        b = w.chromium.launch(channel="msedge" if sys.platform == "win32" else None)
        page = b.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)
        page.goto(url)
        page.set_default_timeout(6500)
        for width in [1366, 375]:
            page.set_viewport_size({"width": width, "height": 900})
            for lang in ["vi", "en"]:
                if page.locator("html").get_attribute("lang") != lang:
                    page.click("#lang")
                assert page.locator("html").get_attribute("lang") == lang
                for k in [
                    "home",
                    "backtest",
                    "calibration",
                    "review",
                    "validation",
                    "proof",
                ]:
                    page.click('nav a[href="#' + k + '"]')
                    page.wait_for_selector('nav a[aria-current][href="#' + k + '"]')
                    assert not errors, errors
                    assert (
                        page.evaluate("document.documentElement.scrollWidth") <= width
                    ), (k, lang, width)
                    if os.getenv("SHOTS") and lang == "vi":
                        page.screenshot(
                            path=os.environ["SHOTS"] + f"/{k}-{width}.png",
                            full_page=True,
                        )
                    if k == "backtest":
                        page.click("[data-year='2019Q1']")
                        assert "776" in page.inner_text("main")
                        page.click("[data-year='2020Q1']")
                    if k in ["review", "calibration"]:
                        page.click("[data-q='2021Q4']")
                        assert (
                            page.locator("[data-q='2021Q4']").get_attribute(
                                "aria-pressed"
                            )
                            == "true"
                        )
                        page.click("[data-q='2021Q2']")
                    if k == "calibration":
                        page.focus("[data-mode='raw']")
                        page.keyboard.press("Enter")
                        assert (
                            page.locator("[data-mode='raw']").get_attribute(
                                "aria-pressed"
                            )
                            == "true"
                        )
                        page.click("[data-mode='adj']")
                    if k == "review":
                        page.fill("#cost", "-1")
                        assert page.locator("[role=alert]").count() == 1
                        page.fill("#cost", "3.25")
                        page.fill("#minutes", "12")
                        page.fill("#limit", "68635")
                        assert page.locator("td button[aria-pressed=true]").count() == 0
                        page.select_option("#choose", "150576")
                        with page.expect_download() as dl:
                            page.click("#csv")
                        rows = list(
                            csv.DictReader(
                                io.StringIO(
                                    dl.value.path().read_text(encoding="utf-8-sig")
                                )
                            )
                        )
                        assert len(rows) == 10
                        (row,) = [r for r in rows if r["selected"] == "true"]
                        assert (
                            row["hits"] == "1004"
                            and float(row["total_cost"]) == 150576 * 3.25
                        )
                        assert float(row["hours"]) == 150576 * 12 / 60
                        page.click("#reset")
        for link in page.locator(".files a").evaluate_all(
            "els=>els.map(e=>e.getAttribute('href'))"
        ):
            if not link.startswith("http"):
                assert page.request.get(url + link).ok, link
        page.goto(url+"?lang=en#review")
        page.click("[data-q='2021Q4']")
        page.fill("#limit","142104")
        page.fill("#cost","4")
        page.click('nav a[href="#home"]')
        assert "142,104" in page.inner_text("h1")
        assert "868" in page.inner_text(".stats")
        page.reload()
        assert "868" in page.inner_text(".stats")
        page.click("#lang")
        assert "142.104" in page.inner_text("h1")
        page.click('nav a[href="#validation"]')
        assert "Giới hạn 142.104 lượt" in page.inner_text("main")
        page.click('nav a[href="#review"]')
        assert page.input_value("#cost")=="4"
        page.fill("#limit","0")
        page.click('nav a[href="#home"]')
        assert "Chưa đủ" in page.inner_text(".hero")
        page.go_back()
        assert page.input_value("#limit")=="0"
        page.click("#reset")
        page.click('nav a[href="#home"]')
        assert "67.262" in page.inner_text(".stats")
        page.click("[data-q='2021Q2']")
        assert "68.636" in page.inner_text(".stats")
        print("PASS synchronized quarter, capacity, navigation, reload, language and zero limit")
        for path in ["../", "../review.html", "../outcomes.html"]:
            assert page.goto(url + path).ok
        assert not errors, errors
        print(
            "PASS 24 views, keyboard, both vintages, errors, CSV, evidence and sibling pages"
        )
        b.close()


if __name__ == "__main__":
    check()
