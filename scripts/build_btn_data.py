#!/usr/bin/env python3
"""Build _data/by_the_numbers.json from the By the Numbers hub and guide HTML files.

Usage:
    python3 scripts/build_btn_data.py          # write _data/by_the_numbers.json
    python3 scripts/build_btn_data.py --check  # verify file is up to date
"""

import argparse
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BTN_DIR = ROOT / "by-the-numbers"
OUT_PATH = ROOT / "_data" / "by_the_numbers.json"


class ExperimentParser(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.labels = {}
        self.current = None
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        attrs = dict(attrs)
        href = attrs.get("href", "")
        classes = attrs.get("class", "").split()
        if "data-experiment" in attrs and href.startswith("#"):
            self.labels[href] = attrs["data-experiment"].strip()
        if "experiment-link" in classes and href.startswith("#"):
            self.current = href
            self.labels[href] = ""

    def handle_data(self, data):
        if self.current:
            self.labels[self.current] += data

    def handle_endtag(self, tag):
        if tag == "a":
            self.current = None


def strip_tags(raw):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", raw))).strip()


def extract_meta(text, attr, value):
    pattern = rf'<meta\s+[^>]*{attr}="{re.escape(value)}"[^>]*content="([^"]*)"'
    m = re.search(pattern, text, re.I)
    if m:
        return html.unescape(m.group(1)).strip()
    pattern2 = rf'<meta\s+[^>]*content="([^"]*)"[^>]*{attr}="{re.escape(value)}"'
    m2 = re.search(pattern2, text, re.I)
    return html.unescape(m2.group(1)).strip() if m2 else ""


def build_data():
    hub_text = (BTN_DIR / "index.html").read_text(encoding="utf-8")

    # Parse topic sections and card order/metadata from hub
    hub_meta = {}
    order = []
    for sec_match in re.finditer(r'<section class="sec"[^>]*>(.*?)</section>', hub_text, re.S):
        sec_html = sec_match.group(1)
        sh_m = re.search(r'<h2 class="sh">(.*?)</h2>', sec_html, re.S)
        topic = strip_tags(sh_m.group(1)) if sh_m else ""
        for card_m in re.finditer(
            r'<a class="entry"[^>]*href="(/by-the-numbers/([^/"]+)/)"[^>]*>(.*?)</a>',
            sec_html,
            re.S,
        ):
            url, slug, inner = card_m.group(1), card_m.group(2), card_m.group(3)
            tag_m = re.search(r'<span class="tag">(.*?)</span>', inner, re.S)
            h2_m = re.search(r"<h2>(.*?)</h2>", inner, re.S)
            p_m = re.search(r"<p>(.*?)</p>", inner, re.S)
            order.append(slug)
            hub_meta[slug] = {
                "slug": slug,
                "url": url,
                "topic": topic,
                "tag": strip_tags(tag_m.group(1)) if tag_m else "",
                "card_title": strip_tags(h2_m.group(1)) if h2_m else slug,
                "card_summary": strip_tags(p_m.group(1)) if p_m else "",
            }

    guide_paths = {p.parent.name: p for p in sorted(BTN_DIR.glob("*/index.html"))}
    if set(order) != set(guide_paths):
        diff = set(order) ^ set(guide_paths)
        raise SystemExit(f"Hub cards and guide directories differ: {sorted(diff)}")

    entries = []
    for slug in order:
        raw = guide_paths[slug].read_text(encoding="utf-8")
        title_m = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
        page_title = strip_tags(title_m.group(1)) if title_m else hub_meta[slug]["card_title"]
        page_title = re.sub(r"\s*\|\s*Ashita(?:\s+AI)?\s*$", "", page_title)
        meta_desc = extract_meta(raw, "name", "description")
        og_image = extract_meta(raw, "property", "og:image")
        exp_parser = ExperimentParser(raw)
        experiments = [
            {"hash": h, "label": re.sub(r"\s+", " ", label).strip()}
            for h, label in exp_parser.labels.items()
            if label.strip()
        ]
        entries.append(
            {
                "slug": slug,
                "title": page_title,
                "url": hub_meta[slug]["url"],
                "topic": hub_meta[slug]["topic"],
                "tag": hub_meta[slug]["tag"],
                "description": meta_desc or hub_meta[slug]["card_summary"],
                "summary": hub_meta[slug]["card_summary"],
                "image": og_image,
                "experiment_count": len(experiments),
                "experiments": experiments,
            }
        )
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Exit non-zero if _data/by_the_numbers.json is stale.")
    args = parser.parse_args()

    data = build_data()
    serialized = json.dumps(data, indent=2, ensure_ascii=False) + "\n"

    if args.check:
        if not OUT_PATH.exists():
            raise SystemExit(f"Missing {OUT_PATH}. Run python3 scripts/build_btn_data.py.")
        current = OUT_PATH.read_text(encoding="utf-8")
        if current != serialized:
            raise SystemExit(f"{OUT_PATH} is out of date. Run python3 scripts/build_btn_data.py.")
        total_exp = sum(e["experiment_count"] for e in data)
        print(f"Verified {len(data)} guides and {total_exp} experiments in _data/by_the_numbers.json.")
        return

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(serialized, encoding="utf-8")
    total_exp = sum(e["experiment_count"] for e in data)
    print(f"Wrote {len(data)} guides and {total_exp} experiments to {OUT_PATH}.")


if __name__ == "__main__":
    main()
