# /// script
# dependencies = ["playwright"]
# ///
"""Run with uv run scripts/check_guide_navigation.py and a local Chrome install."""

import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import expect, sync_playwright

from index_experiments import CATALOG, ROOT, catalog


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args):
        super().__init__(*args, directory=str(ROOT.parent))

    def log_message(self, *args):
        pass


def check_hub(page, hub, guides):
    page.goto(hub)
    field = page.locator("#find-guide")
    expect(field).to_be_visible()
    expect(page.locator(".entry:visible")).to_have_count(len(guides))
    for term, path in [
        ("Drop D", "guitar-and-bass/#t4"),
        ("10 ms", "rhythm/#try-swing"),
        ("deductible", "healthcare-spending/#concentration"),
        ("Lake Mead", "water/#mead"),
        ("PostgreSQL", "postgres/#try-mvcc"),
        ("Tit for Tat", "game-theory/#try-future"),
        ("S3", "data/#try-lakehouse"),
    ]:
        field.fill(term)
        expect(page.locator(f'#matches a[href$="{path}"]')).to_be_visible()
        if term == "Drop D":
            expect(page.locator("#matches article")).to_have_count(1)
    field.fill("zzzzzzzzz")
    expect(page.locator("#search-status")).to_contain_text("No matches")
    field.press("Escape")
    expect(page.locator(".entry:visible")).to_have_count(len(guides))
    field.fill("S3")
    page.locator('#matches a[href$="#try-lakehouse"]').click()
    expect(page.locator("#try-lakehouse:target")).to_be_in_viewport()
    page.locator("#try-lakehouse > .experiment-back").click()
    expect(page.locator("#lakehouse h2").first).to_be_in_viewport()


def check_examples(page, slug):
    if slug == "data":
        expect(page.locator("#lBig")).to_have_text("$240.05/mo")
        page.get_by_role("button", name="Cold partition", exact=False).first.click()
        verdict = page.locator("#lVerdict")
        expect(verdict).to_contain_text("24 scans left, you lose $0.04")
        page.locator("#lMonths").press("ArrowRight")
        expect(verdict).to_contain_text("26 scans left, you save $0.04")
    elif slug == "p-vs-np":
        count = page.locator("#p4Big")
        expect(count).to_have_text("3 servers")
        page.locator('[data-p4="smaller"]').click()
        expect(count).to_have_text("2 servers")
        page.locator('[data-p4="three"]').click()
        for _ in range(10):
            page.locator("#p4Ed > *").first.press("ArrowDown")
        expect(count).to_have_text("2 servers")
        expect(page.locator("#p4Tag")).to_contain_text("suggests 2")
    elif slug == "water":
        for level, drop in [(1200, "7.1 ft"), (950, "25.0 ft")]:
            page.locator("#dStart").evaluate(
                "(el, v) => { el.value = v; el.dispatchEvent(new Event('input')); }", level
            )
            expect(page.locator("#dDrop")).to_contain_text(drop)


def check_width(browser, origin, guides, width):
    hub = origin + "/by-the-numbers/"
    page = browser.new_page(viewport={"width": width, "height": 850}, reduced_motion="reduce")
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(origin + "/") else r.abort())
    errors = []
    page.on("pageerror", lambda error: errors.append((page.url, str(error))))
    check_hub(page, hub, guides)
    for slug, links in guides.items():
        page.goto(hub + slug + "/")
        bad = page.evaluate("""links => {
          const failures = [];
          if (document.documentElement.scrollWidth > innerWidth) failures.push('page overflow');
          const ids = [...document.querySelectorAll('[id]')].map(el => el.id);
          if (ids.length !== new Set(ids).size) failures.push('duplicate id');
          for (const hash of links) {
            const dest = document.getElementById(hash.slice(1));
            if (!dest?.getClientRects().length) failures.push(hash);
          }
          for (const a of document.querySelectorAll('.experiment-link')) {
            const tool = document.getElementById(a.hash.slice(1));
            if (!tool?.querySelector(':scope > .experiment-back')) failures.push(a.hash);
            if (innerWidth < 600 && !a.offsetWidth) failures.push('hidden ' + a.hash);
          }
          return failures;
        }""", list(links))
        assert not bad, (slug, width, bad)
        check_examples(page, slug)
    page.route("**/experiments.json", lambda r: r.abort())
    page.goto(hub)
    expect(page.locator("#finder")).to_be_hidden()
    expect(page.locator(".entry:visible")).to_have_count(len(guides))
    assert not errors, errors
    page.close()
    print(f"{width}px passed for the hub and {len(guides)} guides", flush=True)


if __name__ == "__main__":
    guides = catalog()
    assert guides == json.loads(CATALOG.read_text(encoding="utf-8")), "Rebuild the search catalog"
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server, sync_playwright() as playwright:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            with playwright.chromium.launch(channel="chrome") as browser:
                for width in (390, 1320):
                    check_width(browser, f"http://127.0.0.1:{server.server_port}", guides, width)
        finally:
            server.shutdown()
