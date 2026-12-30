#!/usr/bin/env python3
"""Build the README graphics: the hero, link buttons, icon tiles and terminal.

GitHub strips CSS from README markup and blocks web fonts in images, so the hero and
buttons draw their type as outlines. That keeps the matthummel.com look on every device.
Tokens follow the site's Swiss pass (matthummel-theme: resources/css/swiss.css):
navy on white, square corners, hairline rules, and lime for signals only.

Run after editing:
    pip install fonttools brotli uharfbuzz
    npm pack @fontsource/inter @fontsource/ibm-plex-sans @fontsource/ibm-plex-mono
    # unpack, then copy the four .woff2 files named in FONT_FILES into one folder
    FONT_DIR=/path/to/that/folder python3 .github/scripts/build-header.py
"""

from __future__ import annotations

import html
import io
import os
from functools import lru_cache
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "ui"
FONT_DIR = Path(os.environ.get("FONT_DIR", ROOT / ".fonts"))
FONT_FILES = {
    "display": "inter-latin-800-normal.woff2",
    "label": "inter-latin-700-normal.woff2",
    "body": "ibm-plex-sans-latin-400-normal.woff2",
    "mono": "ibm-plex-mono-latin-500-normal.woff2",
}

# Site tokens (swiss.css). Lime is never a fill behind text and never carries meaning alone.
NAVY = "#0a192f"
WHITE = "#ffffff"
RULE = "#dadde0"  # navy at 15% on white
LIME = "#b6ff00"
MONO = 'ui-monospace, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace'

# Copy mirrors the matthummel.com home hero.
KICKER = "Websites · Apps · Automation"
TITLE_LINES = ["Web & software", "developer", "in Gettysburg, PA"]
TAGLINE_LINES = [
    "I\u2019m Matt Hummel. I build WordPress sites, web apps, and",
    "automations for small businesses and agencies, and I keep",
    "them running after launch.",
]
TICKER = ["matthummel.com", "Est. 2011", "Remote, Eastern Time", "Available for projects"]


@lru_cache(maxsize=None)
def load_font(name: str) -> hb.Font:
    font = TTFont(FONT_DIR / FONT_FILES[name])
    font.flavor = None  # WOFF2 to plain sfnt, which HarfBuzz reads
    buf = io.BytesIO()
    font.save(buf)
    return hb.Font(hb.Face(buf.getvalue()))


def outline(text: str, font_name: str, size: float, x: float, y: float, tracking: float = 0.0) -> tuple[str, float]:
    """Shape text with kerning and return (path data, advance width). Tracking is in em."""
    font = load_font(font_name)
    scale = size / font.face.upem
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": False})
    out: list[str] = []
    pen_x = x

    def pt(px: float, py: float) -> str:
        return f"{pen_x + px * scale:.1f} {y - py * scale:.1f}"

    funcs = hb.DrawFuncs()
    funcs.set_move_to_func(lambda px, py, _d: out.append(f"M{pt(px, py)}"))
    funcs.set_line_to_func(lambda px, py, _d: out.append(f"L{pt(px, py)}"))
    funcs.set_quadratic_to_func(lambda ax, ay, px, py, _d: out.append(f"Q{pt(ax, ay)} {pt(px, py)}"))
    funcs.set_cubic_to_func(lambda ax, ay, bx, by, px, py, _d: out.append(f"C{pt(ax, ay)} {pt(bx, by)} {pt(px, py)}"))
    funcs.set_close_path_func(lambda _d: out.append("Z"))
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        font.draw_glyph(info.codepoint, funcs, None)
        pen_x += pos.x_advance * scale + tracking * size
    return "".join(out), pen_x - x - tracking * size


def text_path(text: str, font_name: str, size: float, x: float, y: float, fill: str, tracking: float = 0.0) -> str:
    return f'<path fill="{fill}" d="{outline(text, font_name, size, x, y, tracking)[0]}"/>'


def hero_svg() -> str:
    """The home hero: mono kicker, big navy headline, one lime rule, navy ticker."""
    width, height, pad = 900, 520, 40
    size, step, top = 96, 88, 156
    headline = "".join(
        text_path(line, "display", size, pad - 4, top + i * step, NAVY, -0.045) for i, line in enumerate(TITLE_LINES[:-1])
    )
    # The lime rule sits under the last line. A white edge on the letters keeps it clear of descenders.
    last_y = top + (len(TITLE_LINES) - 1) * step
    last, last_w = outline(TITLE_LINES[-1], "display", size, pad - 4, last_y, -0.045)
    headline += (
        f'<path fill="{LIME}" d="M{pad} {last_y + 8}h{last_w - 4:.1f}v6h-{last_w - 4:.1f}z"/>'
        f'<path d="{last}" fill="{NAVY}" stroke="{WHITE}" stroke-width="8" stroke-linejoin="round" paint-order="stroke"/>'
    )
    lede = "".join(text_path(line, "body", 19, pad, 392 + i * 27, NAVY) for i, line in enumerate(TAGLINE_LINES))

    # Ticker: facts spread evenly, with the lime square on the availability signal.
    bar_h = 40
    labels = [t.upper() for t in TICKER]
    widths = [outline(t, "mono", 12, 0, 0, 0.12)[1] for t in labels]
    dot = 16
    gap = (width - pad * 2 - sum(widths) - dot) / (len(labels) - 1)
    ticker, x = [], float(pad)
    for i, (label, w) in enumerate(zip(labels, widths)):
        if i == len(labels) - 1:
            ticker.append(f'<rect x="{x:.1f}" y="{height - 24}" width="8" height="8" fill="{LIME}"/>')
            x += dot
        ticker.append(text_path(label, "mono", 12, x, height - 15.8, WHITE, 0.12))
        x += w + gap
    label = html.escape(f"{' '.join(TITLE_LINES)}. {' '.join(TAGLINE_LINES)} {'. '.join(TICKER)}.")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">\n'
        f'  <rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" fill="{WHITE}" stroke="{RULE}"/>\n'
        f'  {text_path(KICKER.upper(), "mono", 13, pad, 50, NAVY, 0.14)}\n'
        f"  {headline}\n  {lede}\n"
        f'  <rect y="{height - bar_h}" width="{width}" height="{bar_h}" fill="{NAVY}"/>\n'
        f"  {''.join(ticker)}\n</svg>\n"
    )


TERMINAL = [
    ("$ whoami", True),
    ("matt: web & software developer", False),
    ("$ ls ./builds", True),
    ("wordpress-sites/  web-apps/  automations/", False),
    ("$ git clone https://github.com/matthummel-pa/labs", True),
    ("$ cd labs && npm install && npm run dev", True),
]


def terminal_svg() -> str:
    """A terminal that reveals one line at a time. Reduced motion shows every line at once."""
    width, height = 900, 208
    lines = "".join(
        f'<text class="t" style="animation-delay:{i * 0.9:.1f}s" x="40" y="{42 + i * 28}" fill="{LIME if cmd else WHITE}">{html.escape(text)}</text>'
        for i, (text, cmd) in enumerate(TERMINAL)
    )
    label = html.escape("Terminal: " + ". ".join(text.lstrip("$ ") for text, _ in TERMINAL))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">
  <style>
    .t {{ font: 500 16px/1 {MONO}; opacity: 0; animation: in .4s ease forwards; }}
    @keyframes in {{ to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .t {{ animation: none; opacity: 1; }} }}
  </style>
  <rect width="{width}" height="{height}" fill="{NAVY}"/>
  {lines}
</svg>
'''


def button_svg(label: str, primary: bool) -> str:
    """Square site button: solid navy, or white with a navy outline."""
    size, pad_x, h = 14, 18, 40
    text_w = outline(label, "label", size, 0, 0)[1]
    w = round(text_w + pad_x * 2)
    fill, ink = (NAVY, WHITE) if primary else (WHITE, NAVY)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">'
        f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" fill="{fill}" stroke="{NAVY}" stroke-width="1.5"/>'
        f'{text_path(label, "label", size, (w - text_w) / 2, h / 2 + 5, ink)}</svg>\n'
    )


# 24x24 line icons for the README section tiles.
LINE_ICONS = {
    "theme": "M3 4h18v16H3zM3 9h18M9 9v11",
    "plug": "M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4",
    "flow": "M4 4h6v6H4zM14 14h6v6h-6zM10 7h4a3 3 0 0 1 3 3v4",
    "search": "M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM20 20l-4-4",
    "eye": "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z",
    "blocks": "M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM16.500 13v7M13 16.500h7",
    "receipt": "M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6",
    "book": "M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11",
    "vault": "M4 4h16v16H4zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM7 20v1M17 20v1",
    "check": "M9 4h6v3H9zM9 5H5v16h14V5h-4M8 13l3 3 5-5",
}


def tile_svg(name: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
        f'<rect x=".75" y=".75" width="46.5" height="46.5" fill="{WHITE}" stroke="{NAVY}" stroke-width="1.5"/>'
        f'<path transform="translate(12,12)" d="{LINE_ICONS[name]}" fill="none" stroke="{NAVY}" stroke-width="1.75" stroke-linecap="square" stroke-linejoin="miter"/></svg>\n'
    )


BUTTONS = [
    ("hire", "Start a project", True),
    ("projects", "See my work", False),
    ("shop", "Shop", False),
    ("code", "Code and repos", False),
    ("linkedin", "LinkedIn", False),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "hero.svg").write_text(hero_svg(), encoding="utf-8")
    (OUT / "terminal.svg").write_text(terminal_svg(), encoding="utf-8")
    for slug, label, primary in BUTTONS:
        (OUT / f"btn-{slug}.svg").write_text(button_svg(label, primary), encoding="utf-8")
    for name in LINE_ICONS:
        (OUT / f"icon-{name}.svg").write_text(tile_svg(name), encoding="utf-8")
    print(f"Wrote the hero, terminal, {len(BUTTONS)} buttons and {len(LINE_ICONS)} icons to {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
