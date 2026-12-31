#!/usr/bin/env python3
"""Render page-specific social cards. Jekyll invokes --site on its output.
Run without --site after building to refresh the checked-in PNG cache.
Optional positional arguments limit that refresh to named PNG files.
"""

import argparse
import base64
import hashlib
import html
import json
import os
import re
import shutil
import socket
import subprocess
import tempfile
import time
import urllib.request
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

from PIL import Image, PngImagePlugin

from preview_metadata import (
    Head, OG_DIR, ORIGIN, add_tags, image_file, preview_tags, public_url, redirect_target,
)

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "images" / "og"
CHROME = (
    os.environ.get("CHROME")
    or shutil.which("google-chrome")
    or shutil.which("google-chrome-stable")
    or shutil.which("chromium")
    or shutil.which("chromium-browser")
    or "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
)
LOGO_PATH = ROOT / "assets" / "images" / "ashita.jpg"
DAWN_PATH = ROOT / "assets" / "images" / "ashita-dawn.webp"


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


def load_dawn_data_uri():
    raw = DAWN_PATH.read_bytes()
    return "data:image/webp;base64," + base64.b64encode(raw).decode("ascii")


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
    <div class="brand"><img src="{logo_uri}"><span>Ashita</span></div>
    <div class="url">ashita.ai/by-the-numbers/{slug}/</div>
  </div>
</div>
</body></html>"""


def btn_hub_html(catalog, logo_uri):
    topics = Counter(item["topic"] for item in catalog)
    chips = "".join(f'<div class="chip"><b>{count}</b>{html.escape(name)}</div>'
                    for name, count in topics.items())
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
    <div class="eyebrow">INTERACTIVE FIELD GUIDES &middot; {len(catalog)} GUIDES</div>
    <h1>By the Numbers</h1>
    <p class="desc">Pick a question, make a guess, then change one thing and see what happens.</p>
    <div class="chips">
      {chips}
    </div>
  </div>
  <div class="foot">
    <div class="brand"><img src="{logo_uri}"><span>Ashita</span></div>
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
h1{{font-family:Georgia,"Times New Roman",serif;font-size:{t_size}px;font-weight:400;line-height:1.1;letter-spacing:-.028em;color:#11161F;max-width:1010px}}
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
    <div class="brand"><img src="{logo_uri}"><span class="name">Ashita</span><span class="tag">&middot; Evan Volgas</span></div>
    <div class="url">{url_esc}</div>
  </div>
</div>
</body></html>"""


def kdtree_svg():
    """Deterministic Mondrian KD-tree SVG matching assets/js/hero-kdtree.js."""
    w, h = 520, 310
    pad, bpad = 10, 22
    bx, by, bw, bh = pad, pad, w - pad * 2, h - pad - bpad

    # Deterministic LCG matching the diagonal clusters in hero-kdtree.js
    state = 8841
    def rng():
        nonlocal state
        state = (state * 1664525 + 1013904223) & 0xFFFFFFFF
        return state / 4294967296.0

    import math
    centers = [
        (bx + bw * 0.77, by + bh * 0.24, min(bw, bh) * 0.21),
        (bx + bw * 0.50, by + bh * 0.50, min(bw, bh) * 0.22),
        (bx + bw * 0.23, by + bh * 0.75, min(bw, bh) * 0.21),
    ]
    pts = []
    for i in range(66):
        if i < 54:
            cx, cy, rad_max = centers[i % 3]
            a = rng() * math.tau
            r = math.sqrt(rng()) * rad_max
            x, y = cx + math.cos(a) * r, cy + math.sin(a) * r
        else:
            x = bx + 10 + rng() * (bw - 20)
            y = by + 10 + rng() * (bh - 20)
        pts.append((max(bx + 6, min(bx + bw - 6, x)), max(by + 6, min(by + bh - 6, y))))

    splits = []
    leaves = []
    def subdivide(sub, x0, y0, x1, y1, depth):
        if len(sub) <= 2 or depth >= 6 or (x1 - x0) < 20 or (y1 - y0) < 20:
            leaves.append((x0, y0, x1, y1))
            return
        vertical = (x1 - x0) >= (y1 - y0)
        sub_sorted = sorted(sub, key=lambda p: p[0] if vertical else p[1])
        mid = len(sub_sorted) // 2
        px, py = sub_sorted[mid]
        if vertical:
            splits.append((px, y0, px, y1, depth))
            subdivide(sub_sorted[:mid], x0, y0, px, y1, depth + 1)
            subdivide(sub_sorted[mid:], px, y0, x1, y1, depth + 1)
        else:
            splits.append((x0, py, x1, py, depth))
            subdivide(sub_sorted[:mid], x0, y0, x1, py, depth + 1)
            subdivide(sub_sorted[mid:], x0, py, x1, y1, depth + 1)

    subdivide(pts, bx, by, bx + bw, by + bh, 0)

    qw, qh = bw * 0.24, bh * 0.30
    qx0 = bx + bw * 0.44 - qw * 0.5
    qy0 = by + bh * 0.56 - qh * 0.5
    qx1, qy1 = qx0 + qw, qy0 + qh

    parts = [f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">']
    touched = 0
    for x0, y0, x1, y1 in leaves:
        if not (x1 < qx0 or x0 > qx1 or y1 < qy0 or y0 > qy1):
            touched += 1
            parts.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}" fill="#C64628" fill-opacity="0.11"/>')
    parts.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="none" stroke="#162B3D" stroke-width="1.6" stroke-opacity="0.88"/>')
    for x0, y0, x1, y1, depth in splits:
        col = "#162B3D" if depth < 2 else "#2C4A6E"
        lw = max(0.7, 1.8 - depth * 0.22)
        op = max(0.30, 0.84 - depth * 0.10)
        parts.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="{lw:.2f}" stroke-opacity="{op:.2f}"/>')
    for px, py in pts:
        inside = qx0 <= px <= qx1 and qy0 <= py <= qy1
        sz = 4.4 if inside else 3.0
        col = "#C64628" if inside else "#2C4A6E"
        op = "0.95" if inside else "0.45"
        parts.append(f'<rect x="{px - sz/2:.1f}" y="{py - sz/2:.1f}" width="{sz:.1f}" height="{sz:.1f}" fill="{col}" fill-opacity="{op}"/>')
    parts.append(f'<rect x="{qx0:.1f}" y="{qy0:.1f}" width="{qw:.1f}" height="{qh:.1f}" fill="none" stroke="#C64628" stroke-width="1.8"/>')
    parts.append(f'<text x="{bx}" y="{by + bh + 16}" font-family="JetBrains Mono, monospace" font-size="11.5" font-weight="500" fill="#2C4A6E" fill-opacity="0.68">{touched} / {len(leaves)} partitions scanned</text>')
    parts.append('</svg>')
    return "".join(parts)


def home_card_html(desc, logo_uri, dawn_uri):
    desc_text = html.escape(truncate(desc, 225)) if desc else ""
    kd_svg = kdtree_svg()
    return f"""<!doctype html>
<html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1200px;height:630px;overflow:hidden;background:#F5F6F0;color:#161616;font-family:"Inter",system-ui,-apple-system,sans-serif;position:relative}}
.topbar{{position:absolute;top:0;left:0;right:0;height:8px;background:#2C4A6E}}
.wrap{{position:relative;height:100%;padding:48px 56px 40px;display:flex;flex-direction:column;justify-content:space-between}}
.meta{{display:flex;align-items:center;justify-content:space-between;font:600 15px/1 "JetBrains Mono",monospace;letter-spacing:.10em;text-transform:uppercase;color:#2C4A6E}}
.meta .dt{{color:#555;font-weight:500;letter-spacing:.06em}}
.hero{{flex:1;display:grid;grid-template-columns:1.08fr 1fr;gap:34px;align-items:center;margin:12px 0}}
h1{{font-family:Georgia,"Times New Roman",serif;font-size:49px;font-weight:400;line-height:1.08;letter-spacing:-.034em;color:#161616}}
h1 em{{color:#2C4A6E;font-style:italic}}
.desc{{margin-top:20px;font-size:20px;line-height:1.5;color:#4B525C;font-weight:400}}
.art{{display:flex;align-items:center;justify-content:center}}
.art svg{{width:100%;height:auto;display:block}}
.foot{{display:flex;align-items:center;justify-content:space-between;padding-top:16px;border-top:1.5px solid #D8DAD0}}
.brand{{display:flex;align-items:center;gap:12px}}
.brand img{{width:34px;height:34px;border-radius:7px}}
.brand .name{{font-weight:700;font-size:18px;color:#161616}}
.brand .tag{{font-size:15px;color:#555;margin-left:4px}}
.url{{font:500 15px/1 "JetBrains Mono",monospace;color:#555}}
</style></head>
<body>
<div class="topbar"></div>
<div class="wrap">
  <div class="meta"><span>Ashita</span><span class="dt">Evan Volgas</span></div>
  <div class="hero">
    <div>
      <h1>I make data systems that survive contact with <em>production.</em></h1>
      <p class="desc">{desc_text}</p>
    </div>
    <div class="art">{kd_svg}</div>
  </div>
  <div class="foot">
    <div class="brand"><img src="{logo_uri}"><span class="name">Ashita</span><span class="tag">&middot; CTO at Ardent</span></div>
    <div class="url">ashita.ai/</div>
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


def optimize_png(raw_png_bytes, out_path, digest):
    from io import BytesIO

    im = Image.open(BytesIO(raw_png_bytes)).convert("RGB")
    if im.size != (1200, 630):
        im = im.resize((1200, 630), Image.Resampling.LANCZOS)
    # High-quality 256-color quantization keeps sharp editorial text at ~25-45 KB
    q = im.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    info = PngImagePlugin.PngInfo()
    info.add_text("ashita-template", digest)
    q.save(out_path, format="PNG", optimize=True, pnginfo=info)


def render(jobs):
    if not jobs:
        return
    if not Path(CHROME).is_file():
        raise RuntimeError("Install Chrome or set CHROME to its executable to render new previews.")
    print(f"Rendering {len(jobs)} OG preview cards (1200x630) via Headless Chrome...")

    port = get_free_port()
    user_data = tempfile.mkdtemp(prefix="og-chrome-")
    chrome_stderr = tempfile.TemporaryFile(mode="w+b")
    chrome_proc = subprocess.Popen(
        [
            CHROME,
            "--headless=new",
            "--no-sandbox",
            "--disable-setuid-sandbox",
            "--disable-dev-shm-usage",
            "--disable-gpu",
            "--no-first-run",
            "--no-default-browser-check",
            "--hide-scrollbars",
            f"--remote-debugging-port={port}",
            f"--user-data-dir={user_data}",
            "--window-size=1200,630",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=chrome_stderr,
    )

    cdp = None
    try:
        ws_url = None
        for _ in range(80):
            if chrome_proc.poll() is not None:
                chrome_stderr.seek(0)
                err = chrome_stderr.read().decode("utf-8", errors="replace").strip()
                raise RuntimeError(
                    f"Headless Chrome exited early (code {chrome_proc.returncode}): {err[-1000:]}"
                )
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
            chrome_stderr.seek(0)
            err = chrome_stderr.read().decode("utf-8", errors="replace").strip()
            raise RuntimeError(f"Could not connect to Headless Chrome CDP: {err[-1000:]}")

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
        for idx, (out_path, html_src, digest) in enumerate(jobs, 1):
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
            optimize_png(raw_png, out_path, digest)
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
        shutil.rmtree(user_data, ignore_errors=True)
        chrome_stderr.close()

    print(f"Done! Wrote {len(jobs)} optimized 1200x630 PNGs to {jobs[0][0].parent} ({total_bytes / 1024 / 1024:.2f} MB)")


def card_html(url, head, logo, dawn, guides, posts):
    route = urlsplit(url).path
    title = head.meta.get("og:title") or head.title.strip()
    desc = head.meta.get("og:description") or head.meta.get("description", "")
    slug = route.strip("/").split("/")[-1]
    if route == "/":
        return home_card_html(desc, logo, dawn)
    if route == "/by-the-numbers/":
        catalog = json.loads((ROOT / "_data/by_the_numbers.json").read_text())
        return btn_hub_html(catalog, logo)
    if route.startswith("/by-the-numbers/") and slug in guides:
        return btn_card_html(dict(guides[slug], desc=desc or guides[slug]["desc"]), logo)

    label, right, accent = "Ashita", "Evan Volgas", "#2C4A6E"
    if route.startswith("/blog/"):
        post = posts.get(route, {})
        series, category = post.get("series"), post.get("category") or "Essay"
        label = ("Series · " + series if series else category).replace("-", " ")
        right = format_date(post.get("date") or head.meta.get("article:published_time", ""))
        accent = CAT_COLORS.get(series, CAT_COLORS.get(category, accent))
    elif route.startswith("/topics/"):
        label, accent = "Reading path", "#5B4B8A"
    elif route.startswith("/projects/"):
        label, accent = "Open source", "#006D73"
    return paper_card_html(label, right, title, desc, "ashita.ai" + route, accent, logo)


def generate(site, publish, requested):
    pages, redirects, cards, jobs = {}, {}, {}, []
    logo = load_logo_data_uri()
    dawn = load_dawn_data_uri()
    guides = {g["slug"]: g for g in parse_btn_hub()}
    search = json.loads((site / "search.json").read_text(encoding="utf-8"))
    posts = {p["url"]: p for p in search["posts"]}
    output = site / OG_DIR.strip("/") if publish else OUT_DIR
    output.mkdir(parents=True, exist_ok=True)
    for path in sorted(site.rglob("*.html")):
        url = public_url(path, site)
        text = path.read_text(encoding="utf-8")
        try:
            head = Head(text)
        except ValueError as error:
            raise ValueError(f"{url}: {error}") from error
        if head.redirect:
            redirects[url] = (path, head)
            continue
        slug = url[len(ORIGIN):].strip("/").removesuffix(".html").replace("/", "-")
        image = head.meta.get("og:image") or ORIGIN + OG_DIR + (slug or "default") + ".png"
        asset = image_file(site, image)
        pages[url] = (path, head, asset)
        if asset.parent != (site / OG_DIR.strip("/")).resolve() or asset.suffix != ".png":
            continue  # Keep custom art and photography.
        if asset.name in cards:
            raise ValueError(f"Duplicate preview {asset.name} on {url} and {cards[asset.name]}")
        cards[asset.name] = url
        if requested and asset.name not in requested:
            continue
        target = output / asset.name
        template = card_html(url, head, logo, dawn, guides, posts)
        digest = hashlib.sha256(template.encode()).hexdigest()
        if not requested and target.exists():
            with Image.open(target) as old:
                if old.info.get("ashita-template") == digest and old.size == (1200, 630):
                    continue
        jobs.append((target, template, digest))
    if not pages or requested.difference(cards):
        raise ValueError(f"Build the site first. Unknown cards: {sorted(requested.difference(cards))}")
    render(jobs)
    if not publish:
        return

    for url, (path, head) in redirects.items():
        target = redirect_target(head, url)
        if target not in pages or target in redirects:
            raise ValueError(f"Missing or chained redirect destination for {url}: {target}")
        pages[url] = (path, *pages[target][1:])

    for url, (path, source, asset) in pages.items():
        text = path.read_text(encoding="utf-8")
        head = redirects[url][1] if url in redirects else source
        canonical = redirect_target(head, url) if head.redirect else url
        if not asset.is_file():
            raise ValueError(f"{url}: missing preview image {asset}")
        with Image.open(asset) as im:
            tags = preview_tags(source, canonical, ORIGIN + "/" + asset.relative_to(site).as_posix(),
                                im.width, im.height, Image.MIME[im.format])
        updated = add_tags(text, head, canonical, tags)
        # Give crawlers a fresh cache key when the actual image changes.
        # Limit the replacement to the head (including its structured data).
        image = tags["og:image"]
        revision = hashlib.sha256(asset.read_bytes()).hexdigest()[:12]
        boundary = updated.lower().index("</head")
        prefix = re.sub(re.escape(image) + r"""(?:\?v=[a-f0-9]+)?(?=["'])""",
                        lambda _: f"{image}?v={revision}", updated[:boundary])
        updated = prefix + updated[boundary:]
        if updated != text:
            path.write_text(updated, encoding="utf-8")
    print(f"Prepared previews for {len(pages)} pages including {len(redirects)} redirects.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, help="Complete previews inside a Jekyll output directory")
    parser.add_argument("images", nargs="*", help="Refresh named cards in the source cache")
    args = parser.parse_args()
    if args.site and args.images:
        parser.error("--site must process the entire build")
    generate((args.site or ROOT / "_site").resolve(), bool(args.site), set(args.images))


if __name__ == "__main__":
    main()
