"""Rebuild the generated parts of the profile README.

1. Draws the newspaper masthead (assets/masthead-light.svg and -dark.svg).
2. Lists the newest posts from rileytrottier.com/feed.xml between the
   <!-- dispatches:start --> and <!-- dispatches:end --> markers in README.md.

Standard library only, so the GitHub Action needs no installs.
Run locally with: python scripts/update_profile.py
"""

import base64
import datetime as dt
import email.utils
import html
import json
import os
import pathlib
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
README = ROOT / "README.md"
FEED_URL = os.environ.get("FEED_URL", "https://rileytrottier.com/feed.xml")
POST_COUNT = 3

# Edit this line to change what the masthead says you're working on.
NOW_BUILDING = "Test cases that check whether an agent uses its tools correctly"

THEMES = {
    # Colours match src/styles.css on rileytrottier.com.
    "light": {"paper": "#EFEDE6", "ink": "#14171C", "soft": "#565B63", "rule": "#C9C5B8", "blue": "#2452B0"},
    "dark": {"paper": "#14171C", "ink": "#ECE9E0", "soft": "#A3A8B0", "rule": "#343941", "blue": "#8FB0F2"},
}

METRICS = json.loads((FONTS / "metrics.json").read_text(encoding="utf-8"))


def text_width(text, font, size):
    m = METRICS[font]
    fallback = m["w"].get("n", m["upm"] // 2)
    return sum(m["w"].get(ch, fallback) for ch in text) * size / m["upm"]


def font_face(family, file):
    data = base64.b64encode((FONTS / file).read_bytes()).decode()
    return f"@font-face{{font-family:'{family}';src:url(data:font/woff;base64,{data}) format('woff')}}"


def masthead_svg(theme, today):
    c = THEMES[theme]
    w, h = 1000, 250
    week = today.isocalendar()[1]
    dateline = f"WEEK {week} · {today.strftime('%B %Y').upper()}"

    # Typing line: label, then each character fades in one after another.
    label, label_size = "NOW BUILDING", 13
    line, line_size = NOW_BUILDING, 24
    gap = 14
    label_w = text_width(label, "schibsted-medium", label_size) + len(label) * 1.3
    line_w = text_width(line, "spectral-italic", line_size)
    start = (w - (label_w + gap + line_w)) / 2
    x = start + label_w + gap
    step = 0.055  # seconds per character
    begin = 0.6
    total = begin + step * len(line)
    chars, stops = [], [(begin / total * 100, x)]
    for i, ch in enumerate(line):
        delay = begin + step * i
        chars.append(
            f'<tspan x="{x:.1f}" style="animation-delay:{delay:.3f}s">{html.escape(ch)}</tspan>'
        )
        x += text_width(ch, "spectral-italic", line_size)
        stops.append((delay / total * 100, x))
    end_x = x
    cursor_frames = "".join(
        f"{pct:.2f}%{{transform:translateX({cx - end_x:.1f}px)}}" for pct, cx in stops
    )
    first_x = start + label_w + gap

    style = (
        font_face("Spectral", "spectral-semibold.woff")
        + font_face("SpectralItalic", "spectral-italic.woff")
        + font_face("Schibsted", "schibsted-medium.woff")
        + f"""
.sans{{font-family:'Schibsted',sans-serif;font-size:13px;letter-spacing:1.3px;fill:{c['soft']}}}
.sub{{font-family:'Schibsted',sans-serif;font-size:15px;fill:{c['ink']}}}
.name{{font-family:'Spectral',Georgia,serif;font-weight:600;font-size:76px;letter-spacing:-0.5px;fill:{c['ink']}}}
.label{{font-family:'Schibsted',sans-serif;font-size:{label_size}px;letter-spacing:1.3px;fill:{c['blue']}}}
.type{{font-family:'SpectralItalic',Georgia,serif;font-style:italic;font-size:{line_size}px;fill:{c['ink']}}}
.type tspan{{opacity:0;animation:show 0.01s linear forwards}}
@keyframes show{{to{{opacity:1}}}}
.cursor{{fill:{c['blue']};transform:translateX({first_x - end_x:.1f}px);animation:move {total:.2f}s linear forwards,blink 1.1s step-end {total:.2f}s infinite}}
@keyframes move{{0%{{transform:translateX({first_x - end_x:.1f}px)}}{cursor_frames}100%{{transform:translateX(0)}}}}
@keyframes blink{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.type tspan{{opacity:1;animation:none}}.cursor{{animation:none;transform:none}}}}
"""
    )

    title = "Riley Trottier, Senior Product Manager at Workday. Building agentic AI for enterprises."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{html.escape(title)}">
<title>{html.escape(title)}</title>
<style>{style}</style>
<rect width="{w}" height="{h}" fill="{c['paper']}"/>
<text class="sans" x="40" y="38">VICTORIA, BC</text>
<text class="sans" x="{w / 2}" y="38" text-anchor="middle">DISPATCHES ON BUILDING WITH AI</text>
<text class="sans" x="{w - 40}" y="38" text-anchor="end">{dateline}</text>
<rect x="40" y="50" width="{w - 80}" height="1" fill="{c['rule']}"/>
<text class="name" x="{w / 2}" y="128" text-anchor="middle">Riley Trottier</text>
<rect x="40" y="146" width="{w - 80}" height="3" fill="{c['ink']}"/>
<text class="sub" x="40" y="174">Senior Product Manager, Workday</text>
<text class="sub" x="{w / 2}" y="174" text-anchor="middle">Building agentic AI for enterprises</text>
<text class="sub" x="{w - 40}" y="174" text-anchor="end">rileytrottier.com</text>
<rect x="40" y="188" width="{w - 80}" height="1" fill="{c['rule']}"/>
<text class="label" x="{start:.1f}" y="224">{label}</text>
<text class="type" y="225">{''.join(chars)}</text>
<rect class="cursor" x="{end_x + 2:.1f}" y="205" width="2" height="25"/>
</svg>
"""


def fetch_posts():
    for attempt in range(4):
        try:
            req = urllib.request.Request(FEED_URL, headers={"User-Agent": "profile-readme-updater"})
            # The site sleeps when idle, so give it time to wake up.
            with urllib.request.urlopen(req, timeout=60) as resp:
                root = ET.fromstring(resp.read())
            break
        except Exception as exc:  # noqa: BLE001
            print(f"Feed fetch failed (attempt {attempt + 1}): {exc}", file=sys.stderr)
            time.sleep(15 * (attempt + 1))
    else:
        return None
    posts = []
    for item in root.iter("item"):
        when = email.utils.parsedate_to_datetime(item.findtext("pubDate"))
        posts.append((when, item.findtext("title").strip(), item.findtext("link").strip()))
    posts.sort(reverse=True)
    return posts[:POST_COUNT]


def update_readme(posts):
    lines = [
        f"- **[{title}]({link})** · {when.strftime('%b')} {when.day}, {when.year}"
        for when, title, link in posts
    ]
    block = "<!-- dispatches:start -->\n" + "\n".join(lines) + "\n<!-- dispatches:end -->"
    text = README.read_text(encoding="utf-8")
    new = re.sub(r"<!-- dispatches:start -->.*?<!-- dispatches:end -->", block, text, flags=re.S)
    if new == text:
        return False
    README.write_text(new, encoding="utf-8")
    return True


def main():
    today = dt.date.today()
    for theme in THEMES:
        (ROOT / "assets" / f"masthead-{theme}.svg").write_text(masthead_svg(theme, today), encoding="utf-8")
    posts = fetch_posts()
    if posts is None:
        # Keep the last good list rather than blanking it.
        print("Feed unavailable; README post list left as it was.", file=sys.stderr)
        return
    print("README updated" if update_readme(posts) else "README post list already current")


if __name__ == "__main__":
    main()
