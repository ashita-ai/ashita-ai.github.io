# /// script
# dependencies = ["playwright"]
# ///
"""Check the built site in local Chrome. Run with uv run scripts/check_reading.py."""
import functools
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1] / '_site'


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def check(browser, origin, width):
    errors = []
    page = browser.new_page(viewport={'width': width, 'height': 900}, reduced_motion='reduce')
    page.set_default_timeout(4500)
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.route('**/*', lambda route: route.continue_() if route.request.url.startswith(origin) else route.abort())

    def visit(path):
        response = page.goto(origin + path)
        assert response.ok, (path, response.status)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (path, width)
        expect(page.locator('h1').first).to_be_visible()

    visit('/')
    expect(page.locator('.opening a[href="/topics/what-i-changed-my-mind-about/"]')).to_be_visible()
    expect(page.locator('.selections li a')).to_have_count(5)
    assert all(page.locator('.selections li a').evaluate_all('(links) => links.map(a => a.pathname.startsWith("/blog/"))'))
    assert page.locator('.opening img').evaluate('img => img.naturalWidth > 0')
    menu = page.locator('.menu-switch')
    nav = page.locator('#primary-links')
    if width <= 850:
        expect(nav).to_be_hidden()
        menu.focus()
        page.keyboard.press('Enter')
        expect(nav).to_be_visible()
        page.keyboard.press('Escape')
        expect(menu).to_be_focused()
        expect(nav).to_be_hidden()
        menu.click()
    nav.get_by_role('link', name='Essays', exact=True).click()
    page.locator('#blog-search').fill('detector that said yes')
    expect(page.locator('#post-list .post-item:visible')).to_have_count(1)
    page.locator('#blog-search-clear').click()
    expect(page.locator('#blog-search')).to_have_value('')
    for path in ('/blog/the-detector-that-said-yes/', '/blog/the-implicit-operator/',
                 '/blog/introducing-engram/', '/blog/the-token-tax/', '/blog/the-compliance-moat/',
                 '/blog/the-factory-without-a-design-department/', '/corrections/', '/about/', '/projects/', '/topics/', '/follow/', '/contact/'):
        visit(path)
    visit('/search/')
    page.locator('#site-search-input').fill('Venture Math')
    page.locator('.search-result-title a[href="/by-the-numbers/venture-math/"]').click()
    expect(page.locator('h1')).to_have_text('Venture Math by the Numbers')
    image = page.locator('meta[property="og:image"]').get_attribute('content')
    assert image.startswith('https://ashita.ai/assets/images/og/btn-venture-math.png')
    expect(page.locator('meta[name="twitter:image"]')).to_have_attribute('content', image)
    expect(page.locator('link[rel="image_src"]')).to_have_attribute('href', image)
    visit('/by-the-numbers/')
    if width <= 850:
        menu.click()
    page.locator('#reading-prefs-btn').click()
    page.locator('[data-pref-theme="dark"]').click()
    page.keyboard.press('Escape')
    visit('/')
    expect(page.locator('html')).to_have_attribute('data-theme', 'dark')
    page.locator('.selections li a').first.click()
    expect(page.locator('h1')).to_have_text('The Detector That Said Yes to Everything')
    expect(page.locator('a[rel="author"]')).to_have_attribute('href', '/about/')
    page.locator('aside.revision-note a').first.click()
    expect(page.locator('#the-detector-that-said-yes:target')).to_be_in_viewport()
    expect(page.locator('details:target > p').first).to_be_visible()
    visit('/blog/introducing-engram/')
    expect(page.locator('.revision-note')).to_have_count(0)
    page.get_by_role('link', name='Revision history').click()
    expect(page.locator('#introducing-engram:target > p').first).to_be_visible()
    visit('/blog/the-cost-of-doubt/')
    expect(page.locator('.essay-follow-up a')).to_have_attribute('href', '/blog/review-was-never-the-gate/')
    assert not errors, (width, errors)
    page.close()
    print(f'{width}px passed', flush=True)


if __name__ == '__main__':
    handler = functools.partial(Handler, directory=str(ROOT))
    with ThreadingHTTPServer(('127.0.0.1', 0), handler) as server, sync_playwright() as pw:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(channel='chrome')
        try:
            for size in (320, 390, 820, 1360):
                check(browser, f'http://127.0.0.1:{server.server_port}', size)
        finally:
            browser.close()
            server.shutdown()
