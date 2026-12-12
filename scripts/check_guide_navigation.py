# /// script
# dependencies = ["playwright"]
# ///
"""Run with uv run scripts/check_guide_navigation.py and a local Chrome install."""

import threading
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1] / "by-the-numbers"


class Guide(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.cards = []
        self.labels = {}
        self.current = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag != "a":
            return
        href = attrs.get("href", "")
        self.links.append(href)
        classes = attrs.get("class", "").split()
        if "entry" in classes:
            self.cards.append(href)
        if "data-experiment" in attrs:
            self.labels[href] = attrs["data-experiment"]
        if "experiment-link" in classes:
            self.current = href
            self.labels[href] = ""

    def handle_data(self, text):
        if self.current:
            self.labels[self.current] += text

    def handle_endtag(self, tag):
        if tag == "a":
            self.current = None


def collect_guides():
    pages = {path.parent.name: Guide(path) for path in sorted(ROOT.glob("*/index.html"))}
    hub = Guide(ROOT / "index.html")
    expected = {f"/by-the-numbers/{slug}/" for slug in pages}
    if set(hub.cards) != expected or len(hub.cards) != len(expected):
        raise ValueError(f"Expected one card per guide. Check {expected ^ set(hub.cards)} and duplicates.")
    for slug, page in [("", hub), *pages.items()]:
        for href in page.links:
            path, _, fragment = href.partition("#")
            if path.startswith("/by-the-numbers/"):
                target = path[len("/by-the-numbers/"):].strip("/")
                dest = pages[target] if target else hub
            elif not path:
                dest = page
            else:
                continue
            if fragment and fragment not in dest.ids:
                raise ValueError(f"{slug or 'hub'} has a broken link to {href}")
    return {slug: page.labels for slug, page in pages.items()}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args):
        super().__init__(*args, directory=str(ROOT.parent))

    def log_message(self, *args):
        pass


def check_hub(page, hub, guides):
    page.goto(hub)
    expect(page.locator(".entry:visible")).to_have_count(len(guides))
    page.locator('.starter a[href$="#try-lakehouse"]').click()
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
    assert not errors, errors
    page.close()
    print(f"{width}px passed for the hub and {len(guides)} guides", flush=True)


if __name__ == "__main__":
    guides = collect_guides()
    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server, sync_playwright() as playwright:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            with playwright.chromium.launch(channel="chrome") as browser:
                for width in (390, 1320):
                    check_width(browser, f"http://127.0.0.1:{server.server_port}", guides, width)
        finally:
            server.shutdown()
