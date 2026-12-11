"""Rebuild the local By the Numbers search catalog, or validate it with --check."""

import argparse
import json
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "by-the-numbers"
CATALOG = ROOT / "experiments.json"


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


def catalog():
    pages = {path.parent.name: Guide(path) for path in sorted(ROOT.glob("*/index.html"))}
    hub = Guide(ROOT / "index.html")
    expected = {f"/by-the-numbers/{slug}/" for slug in pages}
    if set(hub.cards) != expected or len(hub.cards) != len(expected):
        raise ValueError(f"Expected one card per guide. Check {expected ^ set(hub.cards)} and duplicates.")
    for slug, page in [("", hub), *pages.items()]:
        for href, label in page.labels.items():
            if not href.startswith("#") or len(href) < 2 or not label.strip():
                raise ValueError(f"{slug} has an invalid experiment link: {href!r} {label!r}")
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
        if slug and not page.labels:
            raise ValueError(f"{slug} has no experiment links")
    return {slug: page.labels for slug, page in pages.items()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    entries = catalog()
    content = json.dumps(entries, indent=2, ensure_ascii=False) + "\n"
    if args.check:
        if not CATALOG.exists() or CATALOG.read_text(encoding="utf-8") != content:
            raise SystemExit("Refresh search with python3 scripts/index_experiments.py")
    else:
        CATALOG.write_text(content, encoding="utf-8")
    print(f"{len(entries)} guides, {sum(map(len, entries.values()))} experiment links")
