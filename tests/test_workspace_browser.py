"""Exercise the existing workspace in a real browser, using built site files."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import shutil
from threading import Thread

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / "_build/pages"
PUBLIC = "https://brainboxemb.github.io/exp.2026-018.cbpf-documentation/"


def test_compare_and_navigate_workspace():
    chrome = next((path for name in ("google-chrome", "google-chrome-stable", "chromium")
                   if (path := shutil.which(name))), None)
    assert chrome, "Chrome/Chromium is required for the workspace browser check"
    server = ThreadingHTTPServer(
        ("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(PAGES)),
    )
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{server.server_port}"
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(
                executable_path=chrome, headless=True,
                args=["--no-sandbox", "--disable-dev-shm-usage"],
            )
            page = browser.new_page(viewport={"width": 1500, "height": 1000})
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))

            # Resolve published asset links against the candidate being tested,
            # never against an older published version.
            def candidate_asset(route):
                relative = route.request.url.removeprefix(PUBLIC).split("?", 1)[0]
                target = PAGES / relative
                if target.is_dir():
                    target /= "index.html"
                if target.is_file():
                    route.fulfill(path=target)
                else:
                    route.abort()

            page.route(PUBLIC + "**", candidate_asset)
            try:
                page.goto(base + "/mkdocs/workspace/?object=SPEC_BOX&compare=CMD_SOLID_BOX")
                selected = page.locator("[data-eng-root-detail]")
                compared = page.locator("[data-eng-compare-detail]")
                expect(selected.locator("h2")).to_have_text("Rectangular solid")
                expect(compared.locator("h2")).to_have_text("solid.box")
                expect(compared).to_contain_text('"command": "solid.box"')
                expect(selected.locator('img[alt="Actual SolidCraft output"]')).to_be_visible()
                expect(selected.locator('img[alt="Actual SolidCraft output"]')).to_have_js_property("complete", True)
                assert selected.locator('img[alt="Actual SolidCraft output"]').evaluate("(image) => image.naturalWidth") > 0
                page.screenshot(path=str(ROOT / "_build/workspace-browser.png"))

                compared.locator("[data-eng-promote-object-id]").first.click()
                expect(selected.locator("h2")).to_have_text("solid.box")
                expect(compared.locator("h2")).to_have_text("Rectangular solid")
                assert "object=CMD_SOLID_BOX" in page.url and "compare=SPEC_BOX" in page.url

                page.locator("[data-eng-tree-search]").fill("SPEC_CYLINDER")
                expect(page.locator("[data-eng-tree-count]")).to_have_text("1 object")
                page.locator('[data-workspace-root-id="SPEC_CYLINDER"]').click()
                expect(selected.locator("h2")).to_have_text("Cylindrical solid")
                selected.locator('[data-compare-object-id="CMD_SOLID_CYLINDER"]').click()
                expect(compared.locator("h2")).to_have_text("solid.cylinder")

                # Compare the executed stub test directly and inspect its source.
                selected.locator('[data-compare-object-id^="TF_STUB_"]').first.click()
                expect(compared).to_contain_text("CASE_CYLINDER_STUB_CREATE")
                expect(compared).to_contain_text("Given Cylinder(d=8, h=20)")
                expect(compared).to_contain_text("passed")
                compared.locator("a.md-button--primary").click()
                expect(page.locator("h1")).to_contain_text("test_create_a_cylinder")
                # Review the standalone source-owned reference in the actual reader UI.
                page.goto(base + "/mkdocs/reference/ir/demo/")
                article = page.locator("article.md-content__inner")
                expect(article).to_contain_text("Describe a rectangular solid independently of a CAD backend.")
                expect(article).to_contain_text("Positive dimension along X")
                expect(article).to_contain_text("Calculate the volume from the authored dimensions.")
                expect(article).to_contain_text("Return a new box at a relative displacement.")
                page.screenshot(path=str(ROOT / "_build/demo-reference.png"), full_page=True)
                source = article.locator("details").filter(has_text="Source code in").first
                source.locator("summary").click()
                expect(source).to_have_attribute("open", "")
                expect(source).to_contain_text("class DemoBoxIR")
                page.screenshot(path=str(ROOT / "_build/demo-reference-source.png"), full_page=True)
                assert not errors, errors
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
