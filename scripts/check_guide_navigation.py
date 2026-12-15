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
    if slug == "information":
        page.locator("#restore").click()
        expect(page.locator("#fragment")).to_contain_text("spare key")
        page.locator("#scramble").click()
        page.locator("#measureLine").click()
        expect(page.locator("#hText")).to_have_value(page.locator("#fragment").inner_text())
        for message in ("é🙂", "AAAAA", ""):
            page.locator("#hText").fill(message)
            bits = 8 * len(message.encode("utf-8"))
            expect(page.locator("#hMs")).to_contain_text(f"vs {bits} raw")
    elif slug == "ai-compute":
        page.locator('[data-crowd="dec16"]').click()
        expect(page.locator("#myRate")).to_have_text("209")
        expect(page.locator("#totalRate")).to_have_text("3,350")
        expect(page.locator('[data-hm="dec16"]')).to_have_attribute("aria-pressed", "true")
        page.locator('[data-hm="dec1"]').click()
        expect(page.locator("#totalRate")).to_have_text("209")
        page.locator('[data-t="15800,1,8"]').click()
        expect(page.locator("#tKv")).to_contain_text("87.3 / 80 GB")
        expect(page.locator("#tTag")).to_contain_text("Exceeds memory")
        page.locator('[data-t="1800,8,8"]').click()
        expect(page.locator("#tTag")).not_to_contain_text("Exceeds memory")
    elif slug == "traffic-and-routing":
        expect(page.locator("#pkBig")).to_have_text("39.5 ms")
        expect(page.locator("#pkKv")).to_contain_text("59.9 pkt/s")
    elif slug == "symmetry":
        page.locator("#pixels button").first.click()
        assert "1 filled" in page.locator("#hWall").get_attribute("aria-label")
        page.locator("#tileReset").click()
        expect(page.locator("#pixels [aria-pressed=true]")).to_have_count(0)
        page.locator('[data-g="dih"]').click()
        expect(page.locator("#p3Big")).to_have_text("224")
    elif slug == "chords":
        bars = page.locator("#songBars select")
        expect(bars).to_have_count(4)
        for ending, chord in (("Ending B", "Am"), ("Ending A", "C")):
            page.locator("#songChoices").get_by_role("button", name=ending).click()
            assert bars.evaluate_all("els => els.map(el => el.value)") == ["C", "F", "G7", chord]
        bars.last.select_option("Fm")
        expect(page.locator("#songChoices [aria-pressed=true]")).to_have_count(0)
        page.locator("#turnBorrow").click()
        expect(page.locator("#turnRead")).to_contain_text("A → A♭ → G")
        page.locator("#bassChoices").get_by_role("button", name="A", exact=True).click()
        expect(page.locator("#bassRead")).to_contain_text("Am7")
        page.locator("#navStop").click()
    elif slug == "rhythm":
        page.locator("#pkPlay").click()
        page.locator("#pkScenes").get_by_text("Together", exact=True).click()
        page.locator("#pkPairs").get_by_text("B", exact=True).click()
        page.locator("#pkReveal").click()
        expect(page.locator("#pkDetail")).to_contain_text("36 ms")
        page.locator("#fillPlay").click()
        expect(page.locator("#pkPlay")).to_have_attribute("aria-pressed", "false")
        page.locator("#fillModes").get_by_text("By chance").click()
        page.locator("#fillChance").press("End")
        expect(page.locator("#fillPct")).to_have_text("100%")
        page.locator("#stopAll").click()
        expect(page.locator("#fillPlay")).to_have_attribute("aria-pressed", "false")
        expect(page.locator("#swBpm")).to_have_value("120")
        page.locator("#swAmt").evaluate(
            "(el) => { el.value = 54; el.dispatchEvent(new Event('input')); }"
        )
        expect(page.locator("#swBig")).to_have_text("10.0 ms")
    elif slug == "venture-math":
        page.locator('[data-exit="30"]').click()
        expect(page.locator("#fundEnding")).to_contain_text("$298.4M")
        page.locator("#lastCheck").press("ArrowRight")
        expect(page.locator("#fundEnding")).to_contain_text("$321.2M")
        expect(page.locator("#eBig")).to_have_text("3×")
        expect(page.locator("#eSub")).to_contain_text("$350M")
    elif slug == "data":
        page.locator('[data-copy="small"]').click()
        expect(page.locator("#receipt")).to_contain_text("$240.05")
        expect(page.locator("#receipt")).to_be_visible()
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
    elif slug == "magnets":
        page.locator("#raceDrop").click()
        expect(page.locator("#raceResult")).to_contain_text("Plastic took 0.45 s")
        for magnet in ("freeMag", "slowMag"):
            expect(page.locator("#" + magnet)).to_have_css("top", "122px")
    elif slug == "cryptography":
        page.locator("#compareKeys").click()
        expect(page.locator("#keyAnswer")).to_contain_text("90 times")
        page.locator("#newPartner").click()
        expect(page.locator("#callB")).not_to_have_text("19")
        page.locator("#takeNumbers").click()
        expect(page.locator("#p3B")).to_have_value("3")
        expect(page.locator("#p3Big")).to_have_text(f"Shared = {pow(5, 6 * 3, 23)}")
    elif slug == "healthcare-spending":
        expect(page.locator("#samBill")).to_have_text("$3,200")
        page.locator("#remainingDed").press("Home")
        expect(page.locator("#samBill")).to_have_text("$800")
    elif slug == "homelessness":
        expect(page.locator("#juneTotal")).to_have_text("215")
        page.locator("#newEntries").press("Home")
        expect(page.locator("#juneTotal")).to_have_text("170")
    elif slug == "gravity":
        page.locator('[data-a="1.00"]').click()
        page.locator("#p1Trace").click()
        expect(page.locator("#p1Play")).to_have_text("Play")
        page.locator('[data-a="3.00"]').click()
        expect(page.locator("#p1State")).to_contain_text("plunge")
        page.locator("#p1Nudge").click()
        expect(page.locator("#p1State")).to_contain_text("escape")
    elif slug == "founder-equity":
        for _ in range(6):
            page.locator("#roundNext").click()
        expect(page.locator("#yourStake")).to_have_text("25.95%")
        page.locator("#roundNext").click()
        expect(page.locator("#yourStake")).to_have_text("60.00%")
    elif slug == "randomness":
        page.locator("#coinA").click()
        expect(page.locator("#guessCoin")).to_contain_text("Longest streaks")
        page.locator("#newCoins").click()
        expect(page.locator("#guessCoin")).to_contain_text("24 flips")
    elif slug == "the-grid":
        for draw in (1, 3, 2):
            page.locator(f'[data-send="{draw}"]').click()
        expect(page.locator("#shiftLog")).to_contain_text("made it")
        page.locator("#recharge").click()
        expect(page.locator("#charge")).to_have_text("6 MWh")
        page.locator("#batteryType").select_option("2")
        expect(page.locator('[data-send="3"]')).to_be_disabled()
        for draw in (1, 2, 2):
            page.locator(f'[data-send="{draw}"]').click()
        expect(page.locator("#shiftLog")).to_contain_text("totaled 1 MWh")
        expect(page.locator("#charge")).to_have_text("3 MWh")
    elif slug == "data-centers":
        for temp, pue, energy in [(29, "1.45", "1.489"), (35, "1.38", "1.513")]:
            page.locator(f'[data-room="{temp}"]').click()
            expect(page.locator("#pBig")).to_have_text(pue)
            expect(page.locator("#pWork")).to_contain_text(energy + " kWh per job")
    elif slug == "water":
        for level, drop in [(1200, "7.1 ft"), (950, "25.0 ft")]:
            page.locator("#dStart").evaluate(
                "(el, v) => { el.value = v; el.dispatchEvent(new Event('input')); }", level
            )
            expect(page.locator("#dDrop")).to_contain_text(drop)


def check_ranges(page, slug):
    """Catch exceptions and invalid visible results at isolated slider endpoints."""
    count, errors = page.evaluate(r"""async () => {
        const controls = Array.from(document.querySelectorAll('input[type=range]'));
        const errors = [];
        const check = label => {
            const bad = document.body.innerText.match(/.{0,35}(?:\bNaN\b|\[object Object\]|\bInfinity\b).{0,35}/);
            if (bad) errors.push([label, bad[0]]);
        };
        check('initial');
        for (const input of controls) {
            const initial = input.value;
            for (const value of [input.min || '0', input.max || '100', initial]) {
                input.value = value;
                input.dispatchEvent(new Event('input', {bubbles: true}));
                await new Promise(requestAnimationFrame);
                check(input.id + '=' + input.value);
            }
        }
        return [controls.length, errors];
    }""")
    assert not errors, (slug, errors[:4])
    return count


def check_width(browser, origin, guides, width):
    hub = origin + "/by-the-numbers/"
    page = browser.new_page(viewport={"width": width, "height": 850}, reduced_motion="reduce")
    page.route("**/*", lambda r: r.continue_() if r.request.url.startswith(origin + "/") else r.abort())
    errors = []
    page.set_default_timeout(6500)
    page.on("pageerror", lambda error: errors.append((page.url, str(error))))
    check_hub(page, hub, guides)
    ranges = 0
    for slug, links in guides.items():
        page.goto(hub + slug + "/")
        bad = page.evaluate("""links => {
          const failures = [];
          if (document.documentElement.scrollWidth > innerWidth) failures.push('page overflow');
          for (const facts of document.querySelectorAll('.opening-facts')) {
            facts.open = true;
            if (document.documentElement.scrollWidth > innerWidth) failures.push('facts overflow');
            facts.open = false;
          }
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
        if width == 1320:
            page.reload()
            ranges += check_ranges(page, slug)
    if ranges:
        print(f"Checked endpoints and reset for {ranges} sliders", flush=True)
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
