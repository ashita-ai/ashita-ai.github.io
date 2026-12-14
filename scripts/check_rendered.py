"""Check the generated Jekyll site. Run after bundle exec jekyll build."""
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse
from xml.etree import ElementTree


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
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
    pages = {path: Page(path) for path in root.rglob("*.html")}
    for path, page in pages.items():
        base = f"https://ashita.ai/{path.relative_to(root)}"
        for link in page.links:
            url = urlparse(urljoin(base, link))
            if url.hostname != "ashita.ai":
                continue
            dest = root / unquote(url.path).lstrip("/")
            if dest.is_dir():
                dest /= "index.html"
            if not dest.is_file():
                raise ValueError(f"{path} links to missing file {link}")
            if url.fragment and dest in pages and unquote(url.fragment) not in pages[dest].ids:
                raise ValueError(f"{path} links to missing anchor {link}")
    for name in ("feed.xml", "sitemap.xml"):
        ElementTree.parse(root / name)
    json.loads((root / "search.json").read_text(encoding="utf-8"))
    print(f"Checked {len(pages)} pages, feed, sitemap and search index.")


if __name__ == "__main__":
    check(Path(__file__).resolve().parents[1] / "_site")
