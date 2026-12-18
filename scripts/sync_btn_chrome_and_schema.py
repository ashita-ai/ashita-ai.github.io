#!/usr/bin/env python3
"""Sync shared site chrome, reading preferences, accessibility landmarks & ARIA,
JSON-LD schema, and related essay cross-links across the By the Numbers hub and
all 36 interactive guides.

Usage:
    python3 scripts/sync_btn_chrome_and_schema.py          # write/sync all 37 files
    python3 scripts/sync_btn_chrome_and_schema.py --check  # verify files are in sync
"""

from __future__ import annotations

import argparse
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BTN_DIR = ROOT / "by-the-numbers"
POSTS_DIR = ROOT / "_posts"

SITE_URL = "https://ashita.ai"
AUTHOR = {
    "@type": "Person",
    "name": "Evan Volgas",
    "url": f"{SITE_URL}/about/",
}
PUBLISHER = {
    "@type": "Organization",
    "name": "Ashita",
    "url": SITE_URL,
}
COLLECTION_REF = {
    "@type": "CollectionPage",
    "name": "By the Numbers",
    "url": f"{SITE_URL}/by-the-numbers/",
}

NAV_ITEMS = [
    ("Essays", "/blog/"),
    ("Topics", "/topics/"),
    ("By the Numbers", "/by-the-numbers/"),
    ("Projects", "/projects/"),
    ("Search", "/search/"),
    ("About", "/about/"),
]

NAV_PREFS_ITEM = (
    '    <li class="nav-prefs-item"><button type="button" class="prefs-toggle" '
    'id="reading-prefs-btn" aria-haspopup="dialog" aria-expanded="false" '
    'aria-controls="reading-prefs-panel" '
    'aria-label="Reading and display preferences">Aa</button></li>'
)

# Accurate aria-labels for guide <canvas> elements missing an explicit aria-label,
# derived from each canvas's surrounding widget title and paired figure.
CANVAS_ARIA_LABELS: dict[tuple[str, str], str] = {
    (
        "game-theory",
        "p2Can",
    ): "Replicator outcome shading across the 2x2 S-T game map",
    (
        "voice",
        "heroCv",
    ): "Spectrogram of a synthesized voice gliding through five vowels",
}

# Curated high-relevance pairings between By the Numbers guides and listed Ashita essays.
# Every slug is verified against listed _posts/YYYY-MM-DD-<slug>.md on every run.
RELATED_ESSAYS = {
    "ai-compute": [
        "the-token-tax",
    ],
    "postgres": [
        "branching-came-late-to-data",
        "the-week-long-transaction",
        "the-false-conflict",
    ],
    "data": [
        "promote-the-work-not-the-bytes",
        "the-metadata-control-plane",
    ],
    "cryptography": [
        "post-ai-encryption",
    ],
    "riemann": [
        "catching-up-to-riemann",
    ],
    "queues": [
        "the-implicit-operator",
        "the-alarm-budget",
        "the-attention-economy-of-engineering",
    ],
    "randomness": [
        "confidence-is-not-a-signal",
        "the-detector-that-said-yes",
    ],
    "information": [
        "the-intelligence-is-in-the-document",
        "the-seeing-problem",
    ],
    "data-centers": [
        "the-token-tax",
    ],
    "chords": [
        "two-projects-two-verifiers",
    ],
    "rhythm": [
        "two-projects-two-verifiers",
    ],
}

CHROME_CSS_START = "<!-- ashita:chrome-css:start -->"
CHROME_CSS_END = "<!-- ashita:chrome-css:end -->"
SCHEMA_START = "<!-- ashita:schema:start -->"
SCHEMA_END = "<!-- ashita:schema:end -->"
CHROME_ASSETS_START = "<!-- ashita:chrome-assets:start -->"
CHROME_ASSETS_END = "<!-- ashita:chrome-assets:end -->"
PREFS_SCRIPT_START = "<!-- ashita:prefs-script:start -->"
PREFS_SCRIPT_END = "<!-- ashita:prefs-script:end -->"
RELATED_START = "<!-- ashita:related-essays:start -->"
RELATED_END = "<!-- ashita:related-essays:end -->"

FOUC_PREFS_JS = (
    "(function(){"
    "var r=document.documentElement,p={};"
    "try{var raw=localStorage.getItem('ashita-prefs');"
    "if(raw){var parsed=JSON.parse(raw);if(parsed&&typeof parsed==='object')p=parsed;}}catch(e){}"
    "try{"
    "if(p.theme&&p.theme!=='system'&&p.theme!=='auto'){r.setAttribute('data-theme',String(p.theme));}"
    "else if(window.matchMedia&&window.matchMedia('(prefers-contrast: more)').matches){r.setAttribute('data-theme','high-contrast');}"
    "var sz=p.textSize||p.text_size;"
    "if(sz){r.setAttribute('data-text-size',String(sz));}"
    "if(p.dyslexia===true||p.dyslexia==='true'||p.dyslexia==='on'){"
    "r.setAttribute('data-dyslexia','on');"
    "if(!document.getElementById('ashita-dyslexia-font')){"
    "var l=document.createElement('link');"
    "l.id='ashita-dyslexia-font';"
    "l.rel='stylesheet';"
    "l.href='https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:wght@400;600;700&display=swap';"
    "document.head.appendChild(l);"
    "}}"
    "}catch(e){}"
    "})();"
)

RELATED_ESSAYS_CSS = (
    ".related-essays{border-top:1px solid var(--line,#D8DAD0);padding-block:clamp(28px,4vw,44px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px));background:var(--paper,var(--bg,#F5F6F0));color:var(--ink,#141824)}\n"
    ".related-essays .related-essays-inner{max-width:1240px;margin:0 auto}\n"
    ".related-essays .related-essays-eyebrow{font-family:var(--font-mono,var(--mono,\"JetBrains Mono\",ui-monospace,monospace));font-size:12px;font-weight:500;letter-spacing:.08em;text-transform:uppercase;color:var(--accent,var(--indigo,#2C4A6E));margin:0 0 6px;max-width:none}\n"
    ".related-essays h2{font-family:var(--font-mono,var(--mono,\"JetBrains Mono\",ui-monospace,monospace));font-size:clamp(18px,2.6vw,21px);font-weight:600;letter-spacing:-.02em;line-height:1.25;margin:0 0 16px;color:var(--ink,#141824)}\n"
    ".related-essays .related-essays-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:14px;list-style:none;margin:0;padding:0;max-width:none}\n"
    ".related-essays .related-essays-grid li{margin:0}\n"
    ".related-essays .related-essays-card{display:flex;flex-direction:column;height:100%;background:var(--surface,var(--card,#FFFFFF));border:1px solid var(--line,#D8DAD0);border-radius:12px;padding:16px 18px;color:inherit;text-decoration:none;transition:border-color .15s ease}\n"
    ".related-essays .related-essays-card:hover{border-color:var(--accent,var(--indigo,#2C4A6E))}\n"
    ".related-essays .related-essays-card:focus-visible{outline:2px solid var(--accent,var(--indigo,#2C4A6E));outline-offset:2px}\n"
    ".related-essays .related-essays-title{font-family:var(--font-mono,var(--mono,\"JetBrains Mono\",ui-monospace,monospace));font-size:15px;font-weight:600;line-height:1.35;color:var(--ink,#141824);margin:0 0 6px}\n"
    ".related-essays .related-essays-card:hover .related-essays-title{color:var(--accent,var(--indigo,#2C4A6E));text-decoration:underline;text-underline-offset:3px}\n"
    ".related-essays .related-essays-desc{font-size:14px;line-height:1.5;color:var(--muted,#555A6C);margin:0 0 10px;max-width:none}\n"
    ".related-essays .related-essays-cta{margin-top:auto;font-family:var(--font-mono,var(--mono,\"JetBrains Mono\",ui-monospace,monospace));font-size:13px;font-weight:500;color:var(--accent,var(--indigo,#2C4A6E))}\n"
    "@media print{.related-essays{display:none}}"
)


def strip_tags(raw: str) -> str:
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", raw))).strip()


def unquote_yaml(val: str) -> str:
    val = val.strip()
    if len(val) >= 2 and val[0] == '"' and val[-1] == '"':
        inner = val[1:-1]
        return inner.replace('\\"', '"').replace("\\\\", "\\")
    if len(val) >= 2 and val[0] == "'" and val[-1] == "'":
        return val[1:-1].replace("''", "'")
    return val


def load_posts() -> dict[str, dict[str, str]]:
    posts: dict[str, dict[str, str]] = {}
    for path in sorted(POSTS_DIR.glob("*.md")):
        m = re.match(r"^\d{4}-\d{2}-\d{2}-(.+)\.md$", path.name)
        if not m:
            continue
        slug = m.group(1)
        text = path.read_text(encoding="utf-8")
        fm_m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
        fm = fm_m.group(1) if fm_m else ""
        if re.search(r"^sitemap:\s*false\b", fm, re.M):
            continue
        title_m = re.search(r"^title:\s*(.+)$", fm, re.M)
        desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
        title = unquote_yaml(title_m.group(1)) if title_m else slug
        desc = unquote_yaml(desc_m.group(1)) if desc_m else ""
        posts[slug] = {
            "slug": slug,
            "url": f"/blog/{slug}/",
            "title": title,
            "description": desc,
        }
    return posts


def extract_meta(text: str, attr: str, value: str) -> str:
    for pat in (
        rf'<meta\s+[^>]*{attr}="{re.escape(value)}"[^>]*content="([^"]*)"',
        rf'<meta\s+[^>]*content="([^"]*)"[^>]*{attr}="{re.escape(value)}"',
    ):
        m = re.search(pat, text, re.I)
        if m:
            return html.unescape(m.group(1)).strip()
    return ""


def extract_canonical(text: str) -> str:
    for pat in (
        r'<link\s+[^>]*rel="canonical"[^>]*href="([^"]*)"',
        r'<link\s+[^>]*href="([^"]*)"[^>]*rel="canonical"',
    ):
        m = re.search(pat, text, re.I)
        if m:
            return html.unescape(m.group(1)).strip()
    return ""


def extract_title(text: str) -> str:
    m = re.search(r"<title>(.*?)</title>", text, re.S | re.I)
    if not m:
        raise ValueError("Missing <title> tag")
    raw = strip_tags(m.group(1))
    return re.sub(r"\s*\|\s*Ashita(?:\s+AI)?\s*$", "", raw).strip()


def sync_branding(text: str) -> str:
    text = re.sub(r"(\|\s*)Ashita AI(\s*</title>)", r"\1Ashita\2", text)
    text = re.sub(
        r'(<meta\s+[^>]*property="og:site_name"[^>]*content=")Ashita AI(")',
        r"\1Ashita\2",
        text,
    )
    text = re.sub(
        r'(<meta\s+[^>]*(?:property="og:title"|name="twitter:title")[^>]*content="[^"]*?\|\s*)Ashita AI(")',
        r"\1Ashita\2",
        text,
    )
    return text


def render_nav(is_hub: bool) -> str:
    items_html = []
    for label, href in NAV_ITEMS:
        current = ' aria-current="page"' if is_hub and href == "/by-the-numbers/" else ""
        items_html.append(f'    <li><a href="{href}"{current}>{label}</a></li>')
    items_html.append(NAV_PREFS_ITEM)
    return (
        '<header class="gutter"><nav class="site-nav" aria-label="Primary">\n'
        '  <a href="/" style="border:none"><img src="/assets/images/ashita-mark.png" alt="Ashita"></a>\n'
        "  <ul>\n"
        + "\n".join(items_html)
        + "\n  </ul>\n"
        "</nav></header>"
    )


def render_footer(inner_class: str) -> str:
    return (
        f'<footer class="site-foot gutter"><div class="{inner_class}">\n'
        "  <p>&copy; 2026 Ashita</p>\n"
        '  <p><a href="https://github.com/ashita-ai" target="_blank" rel="noopener">GitHub</a>'
        ' &middot; <a href="/follow/">Follow</a>'
        ' &middot; <a href="/feed.xml">RSS</a>'
        ' &middot; <a href="/topics/">Topics</a>'
        ' &middot; <a href="/search/">Search</a>'
        ' &middot; <a href="/projects/">Projects</a>'
        ' &middot; <a href="/corrections/">Corrections</a>'
        ' &middot; <a href="/contact/">Contact</a></p>\n'
        "</div></footer>"
    )


def render_chrome_css_block(has_related: bool) -> str | None:
    if not has_related:
        return None
    return f"{CHROME_CSS_START}\n<style>\n{RELATED_ESSAYS_CSS}\n</style>\n{CHROME_CSS_END}"


def render_chrome_assets_block() -> str:
    return (
        f"{CHROME_ASSETS_START}\n"
        f"<script>{FOUC_PREFS_JS}</script>\n"
        '<link rel="stylesheet" href="/assets/css/chrome.css">\n'
        f"{CHROME_ASSETS_END}"
    )


def render_prefs_script_block() -> str:
    return (
        f"{PREFS_SCRIPT_START}\n"
        '<script src="/assets/js/reading-prefs.js" defer></script>\n'
        f"{PREFS_SCRIPT_END}"
    )


def render_schema_block(data: dict) -> str:
    serialized = json.dumps(data, indent=2, ensure_ascii=False)
    # Defensively prevent accidental </script> termination while keeping valid JSON
    serialized = serialized.replace("</", "<\\/")
    # Verify round-trip JSON validity
    json.loads(serialized)
    return (
        f"{SCHEMA_START}\n"
        '<script type="application/ld+json">\n'
        f"{serialized}\n"
        "</script>\n"
        f"{SCHEMA_END}"
    )


def build_guide_schema(title: str, desc: str, canonical: str, image: str) -> dict:
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "LearningResource",
                "@id": f"{canonical}#resource",
                "name": title,
                "description": desc,
                "url": canonical,
                "image": image,
                "inLanguage": "en",
                "learningResourceType": "Interactive guide",
                "isAccessibleForFree": True,
                "author": AUTHOR,
                "publisher": PUBLISHER,
                "isPartOf": COLLECTION_REF,
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{canonical}#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "Home",
                        "item": f"{SITE_URL}/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "By the Numbers",
                        "item": f"{SITE_URL}/by-the-numbers/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 3,
                        "name": title,
                        "item": canonical,
                    },
                ],
            },
        ],
    }


def build_hub_schema(
    title: str, desc: str, canonical: str, image: str, guides_in_order: list[dict[str, str]]
) -> dict:
    item_list_elements = [
        {
            "@type": "ListItem",
            "position": idx,
            "name": guide["title"],
            "url": guide["canonical"],
        }
        for idx, guide in enumerate(guides_in_order, start=1)
    ]
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": f"{canonical}#collection",
                "name": title,
                "description": desc,
                "url": canonical,
                "image": image,
                "inLanguage": "en",
                "author": AUTHOR,
                "publisher": PUBLISHER,
                "mainEntity": {"@id": f"{canonical}#itemlist"},
            },
            {
                "@type": "ItemList",
                "@id": f"{canonical}#itemlist",
                "name": "By the Numbers Interactive Field Guides",
                "numberOfItems": len(item_list_elements),
                "itemListElement": item_list_elements,
            },
            {
                "@type": "BreadcrumbList",
                "@id": f"{canonical}#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "Home",
                        "item": f"{SITE_URL}/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "By the Numbers",
                        "item": canonical,
                    },
                ],
            },
        ],
    }


def render_related_essays_block(slugs: list[str], posts: dict[str, dict[str, str]]) -> str:
    cards = []
    for post_slug in slugs:
        post = posts[post_slug]
        title_esc = html.escape(post["title"])
        desc_esc = html.escape(post["description"])
        desc_html = (
            f'      <p class="related-essays-desc">{desc_esc}</p>\n' if desc_esc else ""
        )
        cards.append(
            "    <li>\n"
            f'      <a class="related-essays-card" href="{post["url"]}">\n'
            f'        <span class="related-essays-title">{title_esc}</span>\n'
            f"{desc_html}"
            '        <span class="related-essays-cta">Read essay &rarr;</span>\n'
            "      </a>\n"
            "    </li>"
        )
    return (
        f"{RELATED_START}\n"
        '<section class="related-essays" aria-labelledby="related-essays-heading">\n'
        '  <div class="related-essays-inner">\n'
        '    <p class="related-essays-eyebrow">Related essays on the blog</p>\n'
        '    <h2 id="related-essays-heading">Go deeper on Ashita</h2>\n'
        '    <ul class="related-essays-grid">\n'
        + "\n".join(cards)
        + "\n    </ul>\n"
        "  </div>\n"
        "</section>\n"
        f"{RELATED_END}"
    )


def remove_block(text: str, start_marker: str, end_marker: str) -> str:
    pattern = re.compile(
        rf"\n*{re.escape(start_marker)}.*?{re.escape(end_marker)}\n*", re.S
    )
    if pattern.search(text):
        return pattern.sub("\n", text, count=1)
    return text


def upsert_head_block(text: str, start_marker: str, end_marker: str, block: str) -> str:
    pattern = re.compile(
        rf"\n*{re.escape(start_marker)}.*?{re.escape(end_marker)}\n*", re.S
    )
    if pattern.search(text):
        return pattern.sub(lambda _m: f"\n{block}\n", text, count=1)
    head_close = re.search(r"</head>", text, re.I)
    if not head_close:
        raise ValueError("Missing </head> tag")
    idx = head_close.start()
    prefix = text[:idx].rstrip("\n")
    return f"{prefix}\n{block}\n{text[idx:]}"


def upsert_body_end_block(
    text: str, start_marker: str, end_marker: str, block: str
) -> str:
    pattern = re.compile(
        rf"\n*{re.escape(start_marker)}.*?{re.escape(end_marker)}\n*", re.S
    )
    if pattern.search(text):
        return pattern.sub(lambda _m: f"\n{block}\n", text, count=1)
    body_close = re.search(r"</body>", text, re.I)
    if not body_close:
        raise ValueError("Missing </body> tag")
    idx = body_close.start()
    prefix = text[:idx].rstrip("\n")
    return f"{prefix}\n{block}\n{text[idx:]}"


def sync_skip_link(text: str) -> str:
    skip_link = '<a class="skip-link" href="#main-content">Skip to content</a>'
    # Remove any existing skip-link right after <body>
    text = re.sub(
        r"(<body[^>]*>)\s*<a\s+class=\"skip-link\"[^>]*>.*?</a>\s*",
        r"\1\n",
        text,
        count=1,
        flags=re.S | re.I,
    )
    m = re.search(r"<body[^>]*>", text, re.I)
    if not m:
        raise ValueError("Missing <body> tag")
    idx = m.end()
    rest = text[idx:].lstrip("\n")
    return f"{text[:idx]}\n{skip_link}\n{rest}"


def sync_nav(text: str, is_hub: bool) -> str:
    nav_html = render_nav(is_hub)
    pattern = re.compile(
        r'<header class="gutter">\s*<(?:div|nav) class="site-nav"[^>]*>.*?</(?:div|nav)>\s*</header>',
        re.S,
    )
    if not pattern.search(text):
        raise ValueError("Could not find site-nav header block")
    return pattern.sub(lambda _m: nav_html, text, count=1)


def sync_main_landmark(text: str) -> str:
    m_main = re.search(r"<main\b([^>]*)>", text, re.I)
    if m_main:
        attrs = m_main.group(1)
        if re.search(r'\bid="main-content"', attrs):
            return text
        if re.search(r'\bid="', attrs):
            raise ValueError(f"<main> already has a different id: {m_main.group(0)}")
        replacement = f'<main id="main-content"{attrs}>'
        return text[: m_main.start()] + replacement + text[m_main.end() :]

    # No <main> yet: wrap from after sticky toc/top <nav> to before related-essays or site-foot
    m_toc = re.search(r'<nav\s+class="(?:toc|top)"[^>]*>.*?</nav>', text, re.S)
    if not m_toc:
        raise ValueError("Cannot insert <main>: missing toc/top <nav>")
    anchor = re.search(
        rf"(?:{re.escape(RELATED_START)}|<footer\s+class=\"site-foot)", text
    )
    if not anchor:
        raise ValueError("Cannot insert </main>: missing footer anchor")
    if anchor.start() <= m_toc.end():
        raise ValueError("Unexpected order of <nav> and <footer>")

    before = text[: m_toc.end()]
    middle = text[m_toc.end() : anchor.start()].strip("\n")
    after = text[anchor.start() :]
    return f'{before}\n<main id="main-content">\n{middle}\n</main>\n\n{after}'


def sync_related_essays(
    text: str, slug: str | None, posts: dict[str, dict[str, str]]
) -> str:
    existing = re.compile(
        rf"\n*{re.escape(RELATED_START)}.*?{re.escape(RELATED_END)}\n*", re.S
    )
    post_slugs = RELATED_ESSAYS.get(slug) if slug else None
    if not post_slugs:
        if existing.search(text):
            return existing.sub("\n\n", text, count=1)
        return text

    block = render_related_essays_block(post_slugs, posts)
    if existing.search(text):
        return existing.sub(lambda _m: f"\n\n{block}\n\n", text, count=1)

    m_foot = re.search(r'<footer\s+class="site-foot', text)
    if not m_foot:
        raise ValueError("Missing <footer class=\"site-foot\"> for related essays")
    prefix = text[: m_foot.start()].rstrip("\n")
    return f"{prefix}\n\n{block}\n\n{text[m_foot.start():]}"


def sync_footer(text: str) -> str:
    pattern = re.compile(
        r'<footer class="site-foot gutter"><div class="(col|wrap)">.*?</div></footer>',
        re.S,
    )
    m = pattern.search(text)
    if not m:
        raise ValueError("Could not find <footer class=\"site-foot gutter\">")
    inner_class = m.group(1)
    return pattern.sub(lambda _m: render_footer(inner_class), text, count=1)


class _RangeLabelAudit(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.labels_by_for: dict[str, str] = {}
        self.in_label = False
        self.cur_for: str | None = None
        self.cur_buf: list[str] = []
        self.cur_wrapped: list[dict[str, str | None]] = []
        self.ranges: list[dict[str, str | None]] = []
        self.wrapped_ranges: list[tuple[dict[str, str | None], str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = dict(attrs)
        if tag == "label":
            self.in_label = True
            self.cur_for = d.get("for")
            self.cur_buf = []
            self.cur_wrapped = []
        elif tag == "input" and (d.get("type") or "").lower() == "range":
            if self.in_label:
                self.cur_wrapped.append(d)
            else:
                self.ranges.append(d)

    def handle_data(self, data: str) -> None:
        if self.in_label:
            self.cur_buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "label" and self.in_label:
            txt = " ".join("".join(self.cur_buf).split())
            if self.cur_for:
                self.labels_by_for[self.cur_for] = txt
            for r in self.cur_wrapped:
                self.wrapped_ranges.append((r, txt))
            self.in_label = False


def sync_guide_aria(text: str, slug: str) -> str:
    # 1. Ensure every <output ...> tag has aria-live="polite" without altering existing attrs
    def _ensure_output_aria_live(match: re.Match[str]) -> str:
        tag = match.group(0)
        if re.search(r"\baria-live\s*=", tag, re.I):
            return tag
        return f'{tag[:-1]} aria-live="polite">'

    text = re.sub(r"<output\b[^>]*>", _ensure_output_aria_live, text, flags=re.I)

    # 2. Ensure every <canvas ...> tag has role="img" and an accurate aria-label
    def _ensure_canvas_aria(match: re.Match[str]) -> str:
        tag = match.group(0)
        inner = tag[:-1]
        id_m = re.search(r'\bid="([^"]+)"', inner)
        canvas_id = id_m.group(1) if id_m else ""

        if not re.search(r"\brole\s*=", inner, re.I):
            inner = f'{inner} role="img"'
        if not re.search(r"\baria-label(?:ledby)?\s*=", inner, re.I):
            label = CANVAS_ARIA_LABELS.get((slug, canvas_id))
            if not label:
                raise ValueError(
                    f"{slug}: <canvas id={canvas_id!r}> is missing aria-label; "
                    "add an accurate description to CANVAS_ARIA_LABELS"
                )
            inner = f'{inner} aria-label="{html.escape(label, quote=True)}"'
        return f"{inner}>"

    text = re.sub(r"<canvas\b[^>]*>", _ensure_canvas_aria, text, flags=re.I)

    # 3. Ensure dynamically populated range label in randomness has non-empty static fallback text
    if slug == "randomness":
        text = text.replace(
            '<label for="s10P" id="s10PL"></label>',
            '<label for="s10P" id="s10PL">Distribution parameter</label>',
        )

    # Verify 100% of static HTML <input type="range"> controls have an accessible label
    audit = _RangeLabelAudit()
    audit.feed(text)
    audit.close()
    for r in audit.ranges:
        rid = r.get("id") or ""
        has_label = bool(
            (rid and audit.labels_by_for.get(rid, "").strip())
            or (r.get("aria-label") or "").strip()
            or (r.get("aria-labelledby") or "").strip()
        )
        if not has_label:
            raise ValueError(
                f"{slug}: <input type=\"range\" id={rid!r}> is missing an accessible label"
            )
    for r, label_txt in audit.wrapped_ranges:
        if not (label_txt.strip() or (r.get("aria-label") or "").strip()):
            raise ValueError(
                f"{slug}: wrapped <input type=\"range\" id={r.get('id')!r}> has an empty label"
            )

    return text


def parse_hub_order(hub_text: str) -> list[str]:
    order = []
    for card_m in re.finditer(
        r'<a class="entry"[^>]*href="/by-the-numbers/([^/"]+)/"', hub_text
    ):
        order.append(card_m.group(1))
    return order


def sync_page(
    path: Path,
    *,
    is_hub: bool,
    slug: str | None,
    schema_data: dict,
    posts: dict[str, dict[str, str]],
) -> str:
    text = path.read_text(encoding="utf-8")
    has_related = bool(slug and slug in RELATED_ESSAYS)

    chrome_block = render_chrome_css_block(has_related=has_related)
    schema_block = render_schema_block(schema_data)
    chrome_assets_block = render_chrome_assets_block()
    prefs_script_block = render_prefs_script_block()

    if chrome_block is not None:
        text = upsert_head_block(text, CHROME_CSS_START, CHROME_CSS_END, chrome_block)
    else:
        text = remove_block(text, CHROME_CSS_START, CHROME_CSS_END)
    text = upsert_head_block(text, SCHEMA_START, SCHEMA_END, schema_block)
    # Keep chrome-assets last right before </head> so chrome.css wins the cascade
    text = remove_block(text, CHROME_ASSETS_START, CHROME_ASSETS_END)
    text = upsert_head_block(
        text, CHROME_ASSETS_START, CHROME_ASSETS_END, chrome_assets_block
    )
    text = sync_branding(text)
    text = sync_skip_link(text)
    text = sync_nav(text, is_hub=is_hub)
    text = sync_main_landmark(text)
    text = sync_related_essays(text, slug=slug, posts=posts)
    text = sync_footer(text)
    if slug:
        text = sync_guide_aria(text, slug)
    text = upsert_body_end_block(
        text, PREFS_SCRIPT_START, PREFS_SCRIPT_END, prefs_script_block
    )
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify all 37 By the Numbers files are in sync without modifying them.",
    )
    args = parser.parse_args()

    posts = load_posts()
    guide_paths = {p.parent.name: p for p in sorted(BTN_DIR.glob("*/index.html"))}

    # Validate curated essay cross-links against real posts and real guides
    for guide_slug, post_slugs in RELATED_ESSAYS.items():
        if guide_slug not in guide_paths:
            raise SystemExit(f"Unknown guide slug in RELATED_ESSAYS: {guide_slug}")
        for post_slug in post_slugs:
            if post_slug not in posts:
                raise SystemExit(
                    f"Missing post for slug '{post_slug}' (linked from '{guide_slug}')"
                )

    hub_path = BTN_DIR / "index.html"
    hub_text = hub_path.read_text(encoding="utf-8")
    hub_order = parse_hub_order(hub_text)
    if set(hub_order) != set(guide_paths) or len(hub_order) != len(guide_paths):
        diff = sorted(set(hub_order) ^ set(guide_paths))
        raise SystemExit(
            f"Hub guide cards ({len(hub_order)}) do not match guide directories ({len(guide_paths)}): {diff}"
        )

    guides_meta: dict[str, dict[str, str]] = {}
    for slug, path in guide_paths.items():
        raw = path.read_text(encoding="utf-8")
        title = extract_title(raw)
        desc = extract_meta(raw, "name", "description")
        canonical = extract_canonical(raw)
        image = extract_meta(raw, "property", "og:image")
        if not (title and desc and canonical and image):
            raise SystemExit(
                f"Incomplete head metadata in {path}: title={title!r}, desc={bool(desc)}, canonical={canonical!r}, image={image!r}"
            )
        guides_meta[slug] = {
            "slug": slug,
            "title": title,
            "description": desc,
            "canonical": canonical,
            "image": image,
        }

    hub_title = extract_title(hub_text)
    hub_desc = extract_meta(hub_text, "name", "description")
    hub_canonical = extract_canonical(hub_text)
    hub_image = extract_meta(hub_text, "property", "og:image")
    if not (hub_title and hub_desc and hub_canonical and hub_image):
        raise SystemExit("Incomplete head metadata in by-the-numbers/index.html")

    guides_in_order = [guides_meta[slug] for slug in hub_order]
    hub_schema = build_hub_schema(
        hub_title, hub_desc, hub_canonical, hub_image, guides_in_order
    )

    targets: list[tuple[Path, str]] = []
    targets.append(
        (
            hub_path,
            sync_page(
                hub_path,
                is_hub=True,
                slug=None,
                schema_data=hub_schema,
                posts=posts,
            ),
        )
    )
    for slug in sorted(guide_paths):
        meta = guides_meta[slug]
        schema = build_guide_schema(
            meta["title"], meta["description"], meta["canonical"], meta["image"]
        )
        targets.append(
            (
                guide_paths[slug],
                sync_page(
                    guide_paths[slug],
                    is_hub=False,
                    slug=slug,
                    schema_data=schema,
                    posts=posts,
                ),
            )
        )

    changed: list[Path] = []
    for path, updated in targets:
        current = path.read_text(encoding="utf-8")
        if current != updated:
            changed.append(path)
            if not args.check:
                path.write_text(updated, encoding="utf-8")

    paired_count = len(RELATED_ESSAYS)
    link_count = sum(len(v) for v in RELATED_ESSAYS.values())

    if args.check:
        if changed:
            rel_list = "\n  ".join(str(p.relative_to(ROOT)) for p in changed)
            raise SystemExit(
                f"{len(changed)} file(s) out of sync. Run python3 scripts/sync_btn_chrome_and_schema.py:\n  {rel_list}"
            )
        print(
            f"Verified {len(targets)} By the Numbers pages (hub + {len(guide_paths)} guides, "
            f"{paired_count} guides with {link_count} related essay links)."
        )
        return

    print(
        f"Synced {len(changed)}/{len(targets)} By the Numbers pages "
        f"(hub + {len(guide_paths)} guides, {paired_count} guides with {link_count} related essay links)."
    )


if __name__ == "__main__":
    main()
