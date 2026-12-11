"""Check that each day has one entry in the By the Numbers corrections log."""

from datetime import date
from html.parser import HTMLParser
from pathlib import Path


class Corrections(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.days = set()
        self.rows = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "ul" and (self.depth or "corr" in attrs.get("class", "").split()):
            self.depth += 1
        if self.depth != 1:
            return
        if tag == "li":
            self.rows += 1
        if tag == "time":
            day = date.fromisoformat(attrs.get("datetime", ""))
            if day in self.days:
                raise SystemExit(f"Combine all corrections for {day} into one entry.")
            self.days.add(day)

    def handle_endtag(self, tag):
        if self.depth and tag == "ul":
            self.depth -= 1
        if self.depth == 1 and tag == "li" and self.rows != len(self.days):
            raise SystemExit("Each corrections entry needs exactly one date.")


if __name__ == "__main__":
    hub = Path(__file__).resolve().parents[1] / "by-the-numbers" / "index.html"
    log = Corrections()
    log.feed(hub.read_text(encoding="utf-8"))
    log.close()
    if not log.rows or log.rows != len(log.days):
        raise SystemExit("Expected one dated entry per day in the corrections log.")
    print(f"Verified {log.rows} daily corrections entries.")
