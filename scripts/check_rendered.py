"""Check the generated Jekyll site. Run after bundle exec jekyll build."""
import hashlib
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse
from xml.etree import ElementTree

from PIL import Image

from preview_metadata import Head, ORIGIN, image_file, preview_tags, public_url, redirect_target


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.anchors = []
        self.path = path
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        identifier = attrs.get("id")
        if identifier:
            if identifier in self.ids:
                raise ValueError(f"Duplicate id {identifier} on {self.path}")
            self.ids.add(identifier)
        if tag in {"a", "img", "script", "audio", "link", "source"}:
            link = attrs.get("href") or attrs.get("src")
            if link:
                self.links.append(link)
                if tag == "a":
                    self.anchors.append(link)


def check_previews(root, pages):
    by_url = {}
    owners = {}
    for path in pages:
        text = path.read_text(encoding="utf-8")
        url = public_url(path, root)
        try:
            head = Head(text)
            canonical = redirect_target(head, url) if head.redirect else url
            m = head.meta
            if not head.title.strip() or canonical != head.canonical or canonical != m.get("og:url"):
                raise ValueError("Missing title or inconsistent canonical and Open Graph URLs")
            image = m.get("og:image", "")
            asset = image_file(root, image)
            if asset.name == "default.png" and canonical != ORIGIN + "/":
                raise ValueError("Page is using the homepage card")
            if asset in owners and owners[asset] != canonical:
                raise ValueError(f"Also uses the card for {owners[asset]}")
            owners[asset] = canonical
            if not asset.is_file() or asset.stat().st_size > 5_000_000:
                raise ValueError(f"Missing or oversized card {image}")
            with Image.open(asset) as im:
                if im.size != (1200, 630) or im.format not in {"JPEG", "PNG"}:
                    raise ValueError(f"Unexpected preview format {im.format} {im.size}")
                expected = preview_tags(head, canonical, image, *im.size, Image.MIME[im.format])
                im.load()
            revision = hashlib.sha256(asset.read_bytes()).hexdigest()[:12]
            if urlparse(image).query != f"v={revision}":
                raise ValueError("Preview URL does not match the current image")
            if image != head.image_src:
                raise ValueError("Missing or conflicting image_src")
            for key, value in expected.items():
                if not m.get(key) or m[key] != value:
                    raise ValueError(f"Missing or conflicting {key}")
            if not head.redirect:
                for raw in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', text, re.S):
                    schema = json.loads(raw)
                    primary = schema.get("@graph", [schema])[0]
                    if primary.get("url", canonical) != canonical:
                        raise ValueError("Structured data points to a different page")
                    if "description" in primary and html.unescape(primary["description"]) != m["og:description"]:
                        raise ValueError("Structured data has a different description")
                    declared = primary.get("image", image)
                    if isinstance(declared, dict):
                        declared = declared.get("url")
                    if declared != image:
                        raise ValueError("Structured data points to a different image")
            by_url[url] = head
        except (ValueError, OSError) as error:
            raise ValueError(f"{path}: {error}") from error

    for url, head in by_url.items():
        if head.redirect:
            dest = by_url.get(head.canonical)
            # Only compare the preview. Robots and article dates can differ.
            keys = ("og:title", "og:description", "og:image", "og:type")
            if not dest or dest.redirect or any(head.meta[k] != dest.meta[k] for k in keys):
                raise ValueError(f"Redirect has stale preview: {url}")
    print(f"Verified {len(owners)} distinct preview images on {len(pages)} pages.")
    return by_url


def plain_text(value):
    # Jekyll applies smart punctuation to the page but not to search.json.
    table = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "…": "...",
                           "–": "--", "—": "---"})
    return " ".join(html.unescape(value).translate(table).split())


def check_indexes(root, pages, heads):
    sitemap = ElementTree.parse(root / "sitemap.xml")
    links = [loc.text for loc in sitemap.findall("{*}url/{*}loc")]
    if len(links) != len(set(links)):
        raise ValueError("Repeated sitemap entries")
    for url in links:
        if url not in heads or heads[url].canonical != url:
            raise ValueError(f"Noncanonical or missing sitemap entry: {url}")

    # Follow navigable links only. A canonical, stylesheet or sitemap entry
    # cannot on its own make a page reachable by readers.
    linked = set()
    pending = [ORIGIN + "/"]
    destinations = {public_url(path, root): page for path, page in pages.items()}
    while pending:
        url = pending.pop()
        if url in linked or url not in destinations:
            continue
        linked.add(url)
        for href in destinations[url].anchors:
            target = urlparse(urljoin(url, href))
            if target.hostname == "ashita.ai":
                pending.append(ORIGIN + target.path.removesuffix("index.html"))
    orphans = set(links) - linked
    if orphans:
        raise ValueError(f"No reader link from the homepage to {sorted(orphans)}")

    search = json.loads((root / "search.json").read_text(encoding="utf-8"))
    seen = set()
    for group in search.values():
        for item in group:
            url = urljoin(ORIGIN, item["url"])
            if url in seen or url not in links or not item["title"] or not item["description"]:
                raise ValueError(f"Invalid search entry: {url}")
            if plain_text(item["description"]) != plain_text(heads[url].meta["og:description"]):
                raise ValueError(f"Search description differs from page: {url}")
            seen.add(url)
            if item.get("experiments"):
                page = pages[root / urlparse(url).path.lstrip("/") / "index.html"]
                for exp in item["experiments"]:
                    if exp["hash"].removeprefix("#") not in page.ids:
                        raise ValueError(f"Missing experiment: {url}{exp['hash']}")
    for url in links:
        if len(urlparse(url).path.strip("/").split("/")) > 1 and urlparse(url).path.startswith(
                ("/blog/", "/projects/", "/topics/", "/by-the-numbers/")) and url not in seen:
            raise ValueError(f"Missing search entry: {url}")

    feed = ElementTree.parse(root / "feed.xml")
    entries = feed.findall("{*}entry")
    for entry in entries:
        url = entry.find("{*}link").get("href")
        thumbnail = entry.find("{*}thumbnail")
        if url not in heads or thumbnail is None or image_file(root, thumbnail.get("url")) != image_file(
                root, heads[url].meta["og:image"]):
            raise ValueError(f"Invalid feed destination or thumbnail: {url}")
    print(f"Checked {len(links)} sitemap URLs, {len(seen)} search entries and {len(entries)} feed items.")


def check(root):
    # A renamed copy of withdrawn text must not enter a Pages artifact.
    withdrawn = "3266f439867c96056209e7cee1c8613c1bede77fc3f0f107545f7fceda78ed2c"
    for path in root.rglob("*"):
        if path.is_file() and path.stat().st_size == 308678:
            if hashlib.sha256(path.read_bytes()).hexdigest() == withdrawn:
                raise ValueError("Withdrawn decision text in site output")
    public = root / "assets/data/conflict-detection"
    if {item.name for item in public.iterdir()} != {"index.html", "teaching-set.jsonl", "conflict-labels.csv"}:
        raise ValueError("Unexpected contents in the public data directory")
    # Separate GitHub Pages repositories served under the ashita.ai org domain.
    project_site_prefixes = ("/akashi", "/tessera")
    pages = {path: Page(path) for path in root.rglob("*.html")}
    for path, page in pages.items():
        base = f"https://ashita.ai/{path.relative_to(root)}"
        for link in page.links:
            url = urlparse(urljoin(base, link))
            if url.hostname != "ashita.ai":
                continue
            norm_path = unquote(url.path)
            if any(norm_path == prefix or norm_path.startswith(prefix + "/") for prefix in project_site_prefixes):
                continue
            dest = root / norm_path.lstrip("/")
            if dest.is_dir():
                dest /= "index.html"
            if not dest.is_file():
                raise ValueError(f"{path} links to missing file {link}")
            if url.fragment and dest in pages and unquote(url.fragment) not in pages[dest].ids:
                raise ValueError(f"{path} links to missing anchor {link}")
    heads = check_previews(root, pages)
    check_indexes(root, pages, heads)
    print(f"Checked {len(pages)} pages and internal links.")


if __name__ == "__main__":
    check(Path(__file__).resolve().parents[1] / "_site")
