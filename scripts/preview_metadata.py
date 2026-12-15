"""Read preview metadata from the built HTML, including standalone guides."""
import html
import re
from html.parser import HTMLParser
from urllib.parse import unquote, urljoin, urlsplit

ORIGIN = "https://ashita.ai"
OG_DIR = "/assets/images/og/"


def public_url(path, site):
    route = path.relative_to(site).as_posix()
    if path.name == "index.html":
        route = route.removesuffix("index.html")
    return ORIGIN + "/" + route


class Head(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.meta = {}
        self.canonical = self.title = self.redirect = self.image_src = ""
        self.in_title = False
        self.feed(re.split(r"</head\s*>", text, maxsplit=1, flags=re.I)[0])
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        if tag == "link" and a.get("rel") == "image_src":
            if self.image_src:
                raise ValueError("Duplicate image_src")
            self.image_src = a["href"]
        if tag == "link" and a.get("rel") == "canonical":
            if self.canonical:
                raise ValueError("Duplicate canonical link")
            self.canonical = a["href"]
        if tag != "meta":
            return
        if a.get("http-equiv", "").lower() == "refresh":
            match = re.search(r";\s*url\s*=\s*(.*)", a["content"], re.I)
            if match:
                self.redirect = match[1].strip(" '\"")
        for key in (a.get("name", ""), a.get("property", "")):
            if not key.startswith(("og:", "twitter:")) and key not in {"description", "article:published_time"}:
                continue
            if key in self.meta:
                raise ValueError(f"Duplicate {key}")
            self.meta[key] = a.get("content", "").strip()

    def handle_data(self, data):
        if self.in_title:
            self.title += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


def image_file(site, url):
    parts = urlsplit(url)
    if (parts.scheme, parts.netloc) != ("https", "ashita.ai"):
        raise ValueError(f"Expected a local HTTPS preview image, got {url!r}")
    path = (site / unquote(parts.path).lstrip("/")).resolve()
    if site.resolve() not in path.parents:
        raise ValueError(f"Invalid preview path {url}")
    return path


def add_tags(text, head, url, values):
    """Keep existing authored tags. Fail validation on conflicts instead of hiding them."""
    tags = []
    if not head.canonical:
        tags.append(f'<link rel="canonical" href="{html.escape(url)}">')
    if not head.image_src:
        tags.append(f'<link rel="image_src" href="{html.escape(values["og:image"])}">')
    for key, value in values.items():
        if key not in head.meta:
            attr = "property" if key.startswith("og:") else "name"
            tags.append(f'<meta {attr}="{key}" content="{html.escape(value)}">')
    if tags:
        # A redirect's preview must be readable before the refresh or its script.
        anchor = re.search(r'<script\b|<link\s+rel="preconnect"|<style\b|<meta\b[^>]*http-equiv=["\']?refresh|</head\s*>', text, re.I)
        if not anchor:
            raise ValueError(f"{url} needs an HTML head")
        text = text[:anchor.start()] + "\n".join(tags) + "\n" + text[anchor.start():]
    return text


def preview_tags(head, url, image, width, height, kind):
    m = head.meta
    title = m.get("og:title") or head.title.strip()
    desc = m.get("og:description") or m.get("description") or title
    alt = m.get("og:image:alt") or title
    return {
        "description": desc,
        "og:type": m.get("og:type", "website"),
        "og:site_name": "Ashita AI",
        "og:title": title,
        "og:description": desc,
        "og:url": url,
        "og:image": image,
        "og:image:secure_url": image,
        "og:image:width": str(width),
        "og:image:height": str(height),
        "og:image:type": kind,
        "og:image:alt": alt,
        "twitter:card": "summary_large_image",
        "twitter:title": title,
        "twitter:description": desc,
        "twitter:image": image,
        "twitter:image:alt": alt,
    }


def redirect_target(head, url):
    dest = urljoin(url, head.redirect)
    if head.canonical and head.canonical != dest:
        raise ValueError(f"{url} redirects to {dest} but declares {head.canonical}")
    return dest
