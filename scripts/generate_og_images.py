#!/usr/bin/env python3
"""Generate crisp 1200x630 Open Graph / Twitter social preview PNGs for Ashita AI.

Uses local Headless Google Chrome over CDP with Inter + JetBrains Mono fonts,
then optimizes PNGs with Pillow for fast crawler loads (~20-45 KB each).

Usage:
    python3 scripts/generate_og_images.py [blog-example.png ...]
"""

import base64
import glob
import html
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "images" / "og"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LOGO_PATH = ROOT / "assets" / "images" / "ashita.jpg"


def get_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def truncate(s, max_chars=215):
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= max_chars:
        return s
    # Prefer ending cleanly on a complete sentence if >= 75 chars fit
    prefix = s[:max_chars]
    last_dot = max(prefix.rfind(". "), prefix.rfind("? "), prefix.rfind("! "))
    if last_dot >= 75:
        return prefix[: last_dot + 1].strip()
    cut = s[: max_chars - 1].rsplit(" ", 1)[0].rstrip(",;:-")
    return cut + "…"


def load_logo_data_uri():
    raw = LOGO_PATH.read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(raw).decode("ascii")


def parse_btn_hub():
    """Parse all By the Numbers cards (color, tag, title, desc, 3 stats) from hub."""
    hub_html = (ROOT / "by-the-numbers" / "index.html").read_text(encoding="utf-8")
    cards = []
    pattern = re.compile(
        r'<a class="entry" style="--k:([^"]+)" href="/by-the-numbers/([^/"]+)/">\s*'
        r'<span class="tag">(.*?)</span>\s*'
        r'<h2>(.*?)</h2>\s*'
        r'<p>(.*?)</p>\s*'
        r'<dl class="facts">(.*?)</dl>',
        re.S,
    )
    for m in pattern.finditer(hub_html):
        color, slug, tag, title, desc, facts_html = m.groups()
        facts = []
        for fm in re.finditer(r"<div><dd>(.*?)</dd><dt>(.*?)</dt></div>", facts_html, re.S):
            facts.append((fm.group(1).strip(), fm.group(2).strip()))
        cards.append(
            {
                "slug": slug,
                "color": color.strip(),
                "tag": strip_tags(tag),
                "title": strip_tags(title),
                "desc": strip_tags(desc),
                "facts": facts[:3],
            }
        )
    return cards


def parse_posts():
    posts = []
    for p in sorted(glob.glob(str(ROOT / "_posts" / "*.md"))):
        base = os.path.basename(p)
        if base == "2026-02-15-the-context-window-illusion.md":
            continue
        m_fn = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)\.md$", base)
        if not m_fn:
            continue
        fn_date, slug = m_fn.groups()
        raw = Path(p).read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1))
        image = fm.get("image")
        if isinstance(image, dict):
            image = image.get("path")
        if image and image != f"/assets/images/og/blog-{slug}.png":
            continue  # Preserve bespoke photography images already configured
        posts.append(
            {
                "path": p,
                "slug": slug,
                "title": str(fm.get("title", slug)),
                "date": str(fm.get("date", fn_date)),
                "category": str(fm.get("category", "essay")),
                "series": str(fm.get("series", "")),
                "description": str(fm.get("description", "")),
            }
        )
    return posts


def parse_projects():
    projects = []
    for p in sorted(glob.glob(str(ROOT / "_projects" / "*.md"))):
        slug = Path(p).stem
        raw = Path(p).read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1))
        if fm.get("archived"):
            fm["description"] = "Archived. " + fm["description"]
        projects.append(
            {
                "slug": slug,
                "title": str(fm.get("title", slug)),
                "description": str(fm.get("description", "")),
            }
        )
    return projects


def format_date(d):
    import datetime

    try:
        dt = datetime.date.fromisoformat(str(d)[:10])
        return dt.strftime("%b %-d, %Y")
    except Exception:
        return str(d)


def lighten_hex(hex_color, mix=0.45):
    """Lighten a dark accent color so it pops crisply on dark slate backgrounds."""
    h = hex_color.lstrip("#")
    if len(h) != 6:
        return "#67C3D6"
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    r = int(r + (255 - r) * mix)
    g = int(g + (255 - g) * mix)
    b = int(b + (255 - b) * mix)
    return f"#{r:02x}{g:02x}{b:02x}"


def btn_card_html(card, logo_uri):
    accent = card["color"]
    bright = lighten_hex(accent, 0.48)
    title = html.escape(card["title"])
    title_size = 56 if len(card["title"]) <= 26 else (48 if len(card["title"]) <= 34 else 42)
    desc = html.escape(truncate(card["desc"], 205))
    tag = html.escape(card["tag"].upper())
    slug = card["slug"]

    stats_html = ""
    for val, lbl in card["facts"]:
        # Keep safe inline sup/sub/entities in val & lbl
        val_len = len(strip_tags(val))
        vsize = 28 if val_len <= 11 else (23 if val_len <= 16 else 19)
        stats_html += (
            f'<div class="stat">'
            f'<div class="val" style="font-size:{vsize}px">{val}</div>'
            f'<div class="lbl">{lbl}</div>'
            f"</div>"
        )

    return f"""<!doctype html>
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:630px;overflow:hidden;background:#0C131D;color:#F3F5F8;font-family:"Inter",system-ui,-apple-system,sans-serif;position:relative}}
.grid-bg{{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,0.075) 1.2px, transparent 1.2px);background-size:28px 28px;pointer-events:none}}
.topbar{{position:absolute;top:0;left:0;right:0;height:10px;background:linear-gradient(90deg,{accent} 0%,{bright} 100%)}}
.wrap{{position:relative;z-index:2;height:100%;padding:50px 64px 44px;display:flex;flex-direction:column;justify-content:space-between}}
.eyebrow{{display:flex;align-items:center;gap:14px;font:600 16px/1 "JetBrains Mono",monospace;letter-spacing:.12em;text-transform:uppercase;color:{bright}}}
.pill{{background:{accent}33;border:1px solid {bright}66;padding:6px 12px;border-radius:6px;color:{bright}}}
.dot{{width:5px;height:5px;border-radius:50%;background:#64748B}}
.main{{margin-top:16px}}
h1{{font-size:{title_size}px;font-weight:800;line-height:1.06;letter-spacing:-.03em;color:#FFFFFF;max-width:1020px}}
.desc{{margin-top:16px;font-size:22px;line-height:1.42;color:#B8C4D4;max-width:980px;font-weight:400}}
.stats{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:26px}}
.stat{{background:rgba(255,255,255,0.045);border:1px solid rgba(255,255,255,0.11);border-top:3px solid {bright};border-radius:12px;padding:18px 20px 16px}}
.val{{font-family:"JetBrains Mono",monospace;font-weight:700;color:#FFFFFF;line-height:1.15;letter-spacing:-.02em}}
.lbl{{margin-top:8px;font-size:14.5px;line-height:1.32;color:#94A3B8}}
.foot{{display:flex;align-items:center;justify-content:space-between;padding-top:16px;border-top:1px solid rgba(255,255,255,0.10)}}
.brand{{display:flex;align-items:center;gap:12px}}
.brand img{{width:34px;height:34px;border-radius:7px;object-fit:cover}}
.brand span{{font-weight:700;font-size:18px;letter-spacing:-.01em;color:#E2E8F0}}
.url{{font:500 16px/1 "JetBrains Mono",monospace;color:#94A3B8}}
</style></head>
<body>
<div class="grid-bg"></div><div class="topbar"></div>
<div class="wrap">
  <div>
    <div class="eyebrow"><span class="pill">By the Numbers</span><span class="dot"></span><span>{tag}</span></div>
    <div class="main">
      <h1>{title}</h1>
      <p class="desc">{desc}</p>
    </div>
    <div class="stats">{stats_html}</div>
  </div>
  <div class="foot">
    <div class="brand"><img src="{logo_uri}"><span>Ashita AI</span></div>
    <div class="url">ashita.ai/by-the-numbers/{slug}/</div>
  </div>
</div>
</body></html>"""


def btn_hub_html(count, logo_uri):
    return f"""<!doctype html>
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:630px;overflow:hidden;background:#0C131D;color:#F3F5F8;font-family:"Inter",system-ui,-apple-system,sans-serif;position:relative}}
.grid-bg{{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,0.075) 1.2px, transparent 1.2px);background-size:28px 28px}}
.topbar{{position:absolute;top:0;left:0;right:0;height:10px;background:linear-gradient(90deg,#2C4A6E 0%,#00747a 35%,#915c08 70%,#a7391e 100%)}}
.wrap{{position:relative;z-index:2;height:100%;padding:54px 64px 44px;display:flex;flex-direction:column;justify-content:space-between}}
.eyebrow{{font:600 16px/1 "JetBrains Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:#7DD3FC}}
h1{{margin-top:16px;font-size:66px;font-weight:800;line-height:1.03;letter-spacing:-.035em;color:#FFFFFF}}
.desc{{margin-top:18px;font-size:24px;line-height:1.4;color:#B8C4D4;max-width:960px}}
.chips{{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}}
.chip{{font:600 16px/1 "JetBrains Mono",monospace;padding:11px 16px;border-radius:8px;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.14);color:#E2E8F0}}
.chip b{{color:#7DD3FC;margin-right:6px}}
.foot{{display:flex;align-items:center;justify-content:space-between;padding-top:16px;border-top:1px solid rgba(255,255,255,0.10)}}
.brand{{display:flex;align-items:center;gap:12px}}
.brand img{{width:34px;height:34px;border-radius:7px}}
.brand span{{font-weight:700;font-size:18px;color:#E2E8F0}}
.url{{font:500 16px/1 "JetBrains Mono",monospace;color:#94A3B8}}
</style></head>
<body>
<div class="grid-bg"></div><div class="topbar"></div>
<div class="wrap">
  <div>
    <div class="eyebrow">INTERACTIVE FIELD GUIDES &middot; {count} LIVE MODELS</div>
    <h1>By the Numbers</h1>
    <p class="desc">Start with a handful of real numbers, unpack the physical or mathematical mechanism behind them, and push a live browser model until it bends.</p>
    <div class="chips">
      <div class="chip"><b>8</b>Music</div>
      <div class="chip"><b>4</b>Software</div>
      <div class="chip"><b>2</b>Infrastructure</div>
      <div class="chip"><b>4</b>Earth</div>
      <div class="chip"><b>3</b>Physics</div>
      <div class="chip"><b>7</b>Mathematics</div>
      <div class="chip"><b>2</b>Startups</div>
      <div class="chip"><b>4</b>Public Systems</div>
    </div>
  </div>
  <div class="foot">
    <div class="brand"><img src="{logo_uri}"><span>Ashita AI</span></div>
    <div class="url">ashita.ai/by-the-numbers/</div>
  </div>
</div>
</body></html>"""


CAT_COLORS = {
    "second-place": "#9F3A26",
    "architecture": "#1F4E79",
    "ai-failures": "#A7391E",
    "building-with-agents": "#006D73",
    "data-engineering": "#2E6A40",
    "essays": "#5B4B8A",
    "industry": "#8A5A0A",
    "tools": "#2C4A6E",
}


def paper_card_html(eyebrow, right_meta, title, desc, url_text, accent, logo_uri):
    t_len = len(title)
    t_size = 58 if t_len <= 34 else (50 if t_len <= 50 else (43 if t_len <= 68 else 38))
    desc_text = html.escape(truncate(desc, 225)) if desc else ""
    title_esc = html.escape(title)
    eyebrow_esc = html.escape(eyebrow.upper())
    right_esc = html.escape(right_meta)
    url_esc = html.escape(url_text)

    return f"""<!doctype html>
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:630px;overflow:hidden;background:#F5F6F0;color:#11161F;font-family:"Inter",system-ui,-apple-system,sans-serif;position:relative}}
.topbar{{position:absolute;top:0;left:0;right:0;height:10px;background:{accent}}}
.side-rule{{position:absolute;top:52px;bottom:48px;left:56px;width:4px;border-radius:2px;background:{accent}33}}
.wrap{{position:relative;height:100%;padding:54px 72px 46px 88px;display:flex;flex-direction:column;justify-content:space-between}}
.meta{{display:flex;align-items:center;justify-content:space-between;font:600 16px/1 "JetBrains Mono",monospace;letter-spacing:.10em;text-transform:uppercase;color:{accent}}}
.meta .dt{{color:#5C6470;font-weight:500;letter-spacing:.04em}}
.body{{margin-top:26px;flex:1;display:flex;flex-direction:column;justify-content:center}}
h1{{font-size:{t_size}px;font-weight:800;line-height:1.08;letter-spacing:-.03em;color:#0B0F17;max-width:1010px}}
.desc{{margin-top:22px;font-size:23px;line-height:1.45;color:#3F4756;max-width:980px;font-weight:400}}
.foot{{display:flex;align-items:center;justify-content:space-between;padding-top:18px;border-top:1.5px solid #D8DAD0}}
.brand{{display:flex;align-items:center;gap:12px}}
.brand img{{width:36px;height:36px;border-radius:7px}}
.brand .name{{font-weight:700;font-size:19px;color:#0B0F17}}
.brand .tag{{font-size:15px;color:#5C6470;margin-left:6px}}
.url{{font:500 16px/1 "JetBrains Mono",monospace;color:#5C6470}}
</style></head>
<body>
<div class="topbar"></div>
<div class="side-rule"></div>
<div class="wrap">
  <div class="meta"><span>{eyebrow_esc}</span><span class="dt">{right_esc}</span></div>
  <div class="body">
    <h1>{title_esc}</h1>
    <p class="desc">{desc_text}</p>
  </div>
  <div class="foot">
    <div class="brand"><img src="{logo_uri}"><span class="name">Ashita AI</span><span class="tag">&middot; Evan Volgas</span></div>
    <div class="url">{url_esc}</div>
  </div>
</div>
</body></html>"""


class CDPClient:
    """Minimal zero-dependency WebSocket CDP client using Python stdlib."""

    def __init__(self, ws_url):
        import hashlib

        m = re.match(r"ws://([^:/]+):(\d+)(/.*)", ws_url)
        host, port, path = m.group(1), int(m.group(2)), m.group(3)
        self.sock = socket.create_connection((host, port), timeout=30)
        key = base64.b64encode(os.urandom(16)).decode()
        req = (
            f"GET {path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        self.buf = buf.split(b"\r\n\r\n", 1)[1]
        self.msg_id = 0

    def _send_frame(self, payload_bytes):
        mask = os.urandom(4)
        length = len(payload_bytes)
        header = bytearray([0x81])
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header.extend(length.to_bytes(2, "big"))
        else:
            header.append(0x80 | 127)
            header.extend(length.to_bytes(8, "big"))
        header.extend(mask)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload_bytes))
        self.sock.sendall(bytes(header) + masked)

    def _read_exact(self, n):
        while len(self.buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise RuntimeError("WebSocket closed unexpectedly")
            self.buf += chunk
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def _recv_frame(self):
        while True:
            b1, b2 = self._read_exact(2)
            opcode = b1 & 0x0F
            length = b2 & 0x7F
            if length == 126:
                length = int.from_bytes(self._read_exact(2), "big")
            elif length == 127:
                length = int.from_bytes(self._read_exact(8), "big")
            payload = self._read_exact(length)
            if opcode == 0x8:
                raise RuntimeError("WebSocket closed")
            if opcode == 0x9:  # ping -> pong
                continue
            if opcode == 0x1:
                return payload.decode("utf-8")

    def call(self, method, params=None):
        self.msg_id += 1
        mid = self.msg_id
        self._send_frame(json.dumps({"id": mid, "method": method, "params": params or {}}).encode())
        while True:
            msg = json.loads(self._recv_frame())
            if msg.get("id") == mid:
                if "error" in msg:
                    raise RuntimeError(f"CDP error in {method}: {msg['error']}")
                return msg.get("result", {})

    def close(self):
        try:
            self.sock.close()
        except Exception:
            pass


def optimize_png(raw_png_bytes, out_path):
    from io import BytesIO

    im = Image.open(BytesIO(raw_png_bytes)).convert("RGB")
    if im.size != (1200, 630):
        im = im.resize((1200, 630), Image.Resampling.LANCZOS)
    # High-quality 256-color quantization keeps sharp editorial text at ~25-45 KB
    q = im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    q.save(out_path, format="PNG", optimize=True)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    logo_uri = load_logo_data_uri()
    btn_cards = parse_btn_hub()
    posts = parse_posts()
    projects = parse_projects()

    jobs = []
    # 1. By the Numbers hub + all guides
    jobs.append(("btn-index.png", btn_hub_html(len(btn_cards), logo_uri)))
    for c in btn_cards:
        jobs.append((f"btn-{c['slug']}.png", btn_card_html(c, logo_uri)))

    # 2. Top-level pages & site default
    jobs.append(
        (
            "default.png",
            paper_card_html(
                "Ashita AI",
                "ashita.ai",
                "When agents do the work, what still needs human judgment?",
                "Essays and interactive guides by Evan Volgas.",
                "ashita.ai",
                "#2C4A6E",
                logo_uri,
            ),
        )
    )
    jobs.append(
        (
            "blog.png",
            paper_card_html(
                "Writing",
                "Engineering Essays",
                "Ashita AI Blog",
                "Notes on AI agents, database branching, comprehension debt, and building systems that hold up in production.",
                "ashita.ai/blog/",
                "#1F4E79",
                logo_uri,
            ),
        )
    )
    jobs.append(
        (
            "projects.png",
            paper_card_html(
                "Open Source",
                "Akashi & Tessera",
                "Open source projects",
                "Akashi records decisions made by agents. Tessera maps service dependencies and checks proposed changes against contracts.",
                "ashita.ai/projects/",
                "#006D73",
                logo_uri,
            ),
        )
    )
    jobs.append(
        (
            "about.png",
            paper_card_html(
                "About",
                "Evan Volgas",
                "20+ years building data and distributed systems.",
                "I’m CTO at Ardent. I write about building software with AI, learning piano and deciding which parts of the work to keep doing myself.",
                "ashita.ai/about/",
                "#2C4A6E",
                logo_uri,
            ),
        )
    )

    # 3. Projects
    for pr in projects:
        jobs.append(
            (
                f"project-{pr['slug']}.png",
                paper_card_html(
                    "Open Source Project",
                    "Ashita AI",
                    pr["title"],
                    pr["description"],
                    f"ashita.ai/projects/{pr['slug']}/",
                    "#006D73",
                    logo_uri,
                ),
            )
        )

    # 4. Blog posts (without custom photography)
    for post in posts:
        series = post["series"]
        cat = post["category"]
        if series:
            eyebrow = f"Series · {series.replace('-', ' ')}"
            accent = CAT_COLORS.get(series, CAT_COLORS.get(cat, "#2C4A6E"))
        else:
            eyebrow = cat.replace("-", " ") if cat else "Essay"
            accent = CAT_COLORS.get(cat, "#2C4A6E")
        jobs.append(
            (
                f"blog-{post['slug']}.png",
                paper_card_html(
                    eyebrow,
                    format_date(post["date"]),
                    post["title"],
                    post["description"],
                    f"ashita.ai/blog/{post['slug']}/",
                    accent,
                    logo_uri,
                ),
            )
        )

    if sys.argv[1:]:
        requested = set(sys.argv[1:])
        jobs = [(name, page) for name, page in jobs if name in requested]
        unknown = requested.difference(name for name, _ in jobs)
        if unknown:
            raise SystemExit(f"Unknown image names: {sorted(unknown)}")

    print(f"Rendering {len(jobs)} OG preview cards (1200x630) via Headless Chrome...")

    port = get_free_port()
    user_data = tempfile.mkdtemp(prefix="og-chrome-")
    chrome_proc = subprocess.Popen(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            f"--remote-debugging-port={port}",
            f"--user-data-dir={user_data}",
            "--window-size=1200,630",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    cdp = None
    try:
        ws_url = None
        for _ in range(50):
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=1) as r:
                    targets = json.loads(r.read().decode())
                    for t in targets:
                        if t.get("type") == "page" and t.get("webSocketDebuggerUrl"):
                            ws_url = t["webSocketDebuggerUrl"]
                            break
                if ws_url:
                    break
            except Exception:
                time.sleep(0.15)
        if not ws_url:
            raise RuntimeError("Could not connect to Headless Chrome CDP")

        cdp = CDPClient(ws_url)
        cdp.call("Page.enable")
        cdp.call("Runtime.enable")
        cdp.call(
            "Emulation.setDeviceMetricsOverride",
            {"width": 1200, "height": 630, "deviceScaleFactor": 1, "mobile": False},
        )

        # Warm Google Fonts once on first page load
        t0 = time.time()
        total_bytes = 0
        for idx, (fname, html_src) in enumerate(jobs, 1):
            data_url = "data:text/html;charset=utf-8," + urllib.request.quote(html_src)
            cdp.call("Page.navigate", {"url": data_url})
            # Wait for fonts & layout
            cdp.call(
                "Runtime.evaluate",
                {
                    "expression": "new Promise(r => document.fonts.ready.then(() => requestAnimationFrame(() => requestAnimationFrame(() => r(true)))))",
                    "awaitPromise": True,
                },
            )
            shot = cdp.call("Page.captureScreenshot", {"format": "png", "fromSurface": True})
            raw_png = base64.b64decode(shot["data"])
            out_path = OUT_DIR / fname
            optimize_png(raw_png, out_path)
            total_bytes += out_path.stat().st_size
            if idx % 20 == 0 or idx == len(jobs):
                print(f"  [{idx}/{len(jobs)}] rendered ({total_bytes / 1024 / 1024:.2f} MB total, {time.time() - t0:.1f}s)")
    finally:
        if cdp:
            cdp.close()
        chrome_proc.terminate()
        try:
            chrome_proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            chrome_proc.kill()
        subprocess.run(["rm", "-rf", user_data], check=False)

    print(f"Done! Wrote {len(jobs)} optimized 1200x630 PNGs to {OUT_DIR} ({total_bytes / 1024 / 1024:.2f} MB)")


if __name__ == "__main__":
    main()
