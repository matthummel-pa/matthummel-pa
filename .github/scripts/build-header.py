#!/usr/bin/env python3
"""Build the README header graphics: the hero panel, link buttons and icon tiles.

GitHub strips CSS from README markup, so type and styling live in SVGs under assets/ui/.
The look is the light matthummel.com palette and stays light in both GitHub themes.

Run once after editing: python3 .github/scripts/build-header.py
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "ui"

# Site tokens (resources/css/theme-tokens.css, studio.css, site-extras.css).
BLUE_500 = "#1d6fe0"
BLUE_900 = "#071a33"
BLUE_800 = "#0b2a52"
BLUE_700 = "#1444a8"
GRAY_700 = "#2f3a4d"
HU_NAVY = "#0a1a33"
HU_INK = "#f1f5fb"
HU_BLUE = "#3b82f6"
HU_CYAN = "#22d3ee"
HU_LIME = "#a3e635"

FONT = 'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif'
BODY = '"IBM Plex Sans", Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif'

# Home-hero tokens (hero-collage.css, studio.css brand layer).
HERO_BLUE_800 = "#0a1a33"
HERO_BLUE_900 = "#050d1c"
HERO_DEEP = "#040b18"
HERO_INK = "#ffffff"
HERO_LEDE = "#c9d9ef"
HERO_CYAN_300 = "#67e8f9"
HERO_BLUE_400 = "#60a5fa"
HERO_CYAN_400 = "#22d3ee"
HERO_LIME_300 = "#bef264"
HERO_PILL = "rgba(10, 26, 51, .94)"
HERO_PILL_LINE = "rgba(143, 189, 240, .22)"
HERO_PILL_INK = "#93c5fd"
MONO = 'ui-monospace, "SF Mono", Menlo, Consolas, "Liberation Mono", monospace'

# Copy mirrors the matthummel.com home hero.
KICKER = "Websites · Apps · Automation"
TITLE_LINES = ["Web & software developer", "in Gettysburg, PA"]
TAGLINE_LINES = [
    "I\u2019m Matt Hummel. I build custom WordPress sites, full-stack",
    "apps, and automated workflows for small businesses and",
    "agencies, then keep them running after launch.",
]
TITLE = " ".join(TITLE_LINES)
TAGLINE = " ".join(TAGLINE_LINES)
META = ["Gettysburg, PA", "Remote anywhere", "America/New_York", "PHP 8.3"]

ICONS = {
    "mail": "M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2zm0 2v.5l8 5 8-5V6H4zm16 3-8 5-8-5v9h16V9z",
    "pen": "M12 20h9M16.5 3.5a2.1 2.1 0 1 1 3 3L7 19l-4 1 1-4 12.5-12.5z",
    "grid": "M3 3h8v8H3zM13 3h8v8h-8zM3 13h8v8H3zM13 13h8v8h-8z",
    "code": "m16 18 6-6-6-6M8 6l-6 6 6 6",
    "linkedin": "M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.55V9h3.57v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.72v20.56C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.72V1.72C24 .77 23.2 0 22.22 0z",
    "github": "M12 .3a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2c-3.3.7-4-1.6-4-1.6-.6-1.4-1.4-1.8-1.4-1.8-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17 6.7 18 7 18 7c.7 1.7.2 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .3z",
}

# Light only: the header reads the same in GitHub's light and dark themes.
STYLE_VARS = f"""
    :root {{ --btn-surface: #ffffff; --btn-surface-ink: {HU_NAVY}; }}
"""

# The brand ring every site button wears: blue → cyan → lime.
RING_GRADIENT = (
    f'<linearGradient id="ring" x1="0" x2="1" y1="0" y2="0">'
    f'<stop offset="0" stop-color="{HU_BLUE}"/><stop offset=".52" stop-color="{HU_CYAN}"/>'
    f'<stop offset="1" stop-color="{HU_LIME}"/></linearGradient>'
)


def hero_svg() -> str:
    """The light home header: pale panel, dot grid, gradient headline, three cards."""
    width, height = 900, 300
    pad = 36
    headline = "".join(
        f'<text class="title" x="{pad - 2}" y="{104 + i * 44}">{html.escape(line)}</text>'
        for i, line in enumerate(TITLE_LINES)
    )
    lede = "".join(
        f'<text class="lede" x="{pad}" y="{184 + i * 24}">{html.escape(line)}</text>'
        for i, line in enumerate(TAGLINE_LINES)
    )
    chips, x = [], pad
    for label in META:
        w = 8 * len(label) + 34
        chips.append(
            f'<g transform="translate({x},252)"><rect width="{w}" height="30" rx="15" class="pill"/>'
            f'<circle cx="15" cy="15" r="3.5" class="dot"/>'
            f'<text x="26" y="19.5" class="pillt">{html.escape(label)}</text></g>'
        )
        x += w + 10
    cards = []
    for i, (title, sub, icon) in enumerate(CARDS):
        cards.append(
            f'<g transform="translate(646,{34 + i * 70})"><rect class="card" width="218" height="58" rx="14"/>'
            f'<rect x="10" y="10" width="38" height="38" rx="10" fill="#eaf1fd"/>'
            f'<g transform="translate(17,17)" class="ci"><path d="{LINE_ICONS[icon]}"/></g>'
            f'<text class="ct" x="60" y="26">{html.escape(title)}</text>'
            f'<text class="cs" x="60" y="44">{html.escape(sub)}</text></g>'
        )
    kick_w = round(8.4 * len(KICKER) + 30)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(TITLE)}. {html.escape(TAGLINE)}">
  <style>
    .kick {{ fill: #ffffff; stroke: #bcc8dc; }}
    .kickt {{ font: 700 12px/1 {FONT}; fill: #1650b8; letter-spacing: .08em; text-transform: uppercase; }}
    .title {{ font: 900 40px/1 {FONT}; fill: url(#head); letter-spacing: -.04em; }}
    .lede {{ font: 400 17px/1.5 {BODY}; fill: #1f2b40; }}
    .pill, .card {{ fill: #ffffff; stroke: #bcc8dc; stroke-width: 1; }}
    .dot {{ fill: #1d5fd6; }}
    .pillt {{ font: 700 13px/1 {FONT}; fill: #1f2b40; }}
    .ct {{ font: 800 15px/1 {FONT}; fill: #0a1222; }}
    .cs {{ font: 400 12px/1 {BODY}; fill: #36435a; }}
    .ci {{ fill: none; stroke: #1650b8; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }}
  </style>
  <defs>
    {RING_GRADIENT}
    <linearGradient id="sky" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eaf0f8"/></linearGradient>
    <linearGradient id="head" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#15803d"/><stop offset="1" stop-color="#1d5fd6"/></linearGradient>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#1d5fd6" fill-opacity=".13"/></pattern>
    <clipPath id="clip"><rect width="{width}" height="{height}" rx="20"/></clipPath>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="{width}" height="{height}" fill="url(#sky)"/>
    <rect width="{width}" height="{height}" fill="url(#dots)"/>
    <rect y="0" width="{width}" height="5" fill="url(#ring)"/>
  </g>
  <rect x=".75" y=".75" width="{width - 1.5}" height="{height - 1.5}" rx="20" fill="none" stroke="#bcc8dc" stroke-width="1.5"/>
  <g transform="translate({pad},30)"><rect class="kick" x=".5" y=".5" width="{kick_w}" height="28" rx="14"/><circle class="dot" cx="16" cy="14.5" r="3.5"/><text class="kickt" x="28" y="19">{html.escape(KICKER)}</text></g>
  {headline}
  {lede}
  {''.join(chips)}
  {''.join(cards)}
</svg>
'''


TERMINAL = [
    ("$ whoami", "#a3e635"),
    ("matt: web & software developer", "#e2e8f0"),
    ("$ ls ./builds", "#a3e635"),
    ("wordpress-sites/  full-stack-apps/  automations/", "#67e8f9"),
    ("$ git clone https://github.com/matthummel-pa/labs", "#a3e635"),
    ("$ cd labs && npm install && npm run dev", "#a3e635"),
]


def terminal_svg() -> str:
    """A terminal that reveals one line at a time. Reduced motion shows every line at once."""
    width, height = 900, 232
    lines = "".join(
        f'<text class="t" style="animation-delay:{i * 0.9:.1f}s" x="28" y="{74 + i * 27}" fill="{color}">{html.escape(text)}</text>'
        for i, (text, color) in enumerate(TERMINAL)
    )
    label = html.escape("Terminal: " + ". ".join(text.lstrip("$ ") for text, _ in TERMINAL))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">
  <style>
    .t {{ font: 500 15px/1 {MONO}; opacity: 0; animation: in .4s ease forwards; }}
    @keyframes in {{ to {{ opacity: 1; }} }}
    @media (prefers-reduced-motion: reduce) {{ .t {{ animation: none; opacity: 1; }} }}
  </style>
  <rect width="{width}" height="{height}" rx="14" fill="{HU_NAVY}"/>
  <circle cx="28" cy="26" r="6" fill="#f87171"/><circle cx="48" cy="26" r="6" fill="#fbbf24"/><circle cx="68" cy="26" r="6" fill="#4ade80"/>
  <path d="M0 46h{width}" stroke="#1e3a5f"/>
  {lines}
</svg>
'''


def button_svg(label: str, icon: str, primary: bool) -> str:
    # 3px of air on every side for the cyan halo (box-shadow 0 0 0 3px on the site).
    halo = 3
    # Compact: five buttons must sit on one line under the 900px hero (~660px total).
    pill_h = 32
    w = 8 * len(label) + 46 + halo * 2
    h = pill_h + halo * 2
    fill = HU_NAVY if primary else "var(--btn-surface)"
    text = HU_INK if primary else "var(--btn-surface-ink)"
    halo_alpha = ".10" if primary else ".08"
    path = ICONS[icon]
    stroke_icon = icon in ("pen", "code", "grid")
    icon_svg = (
        f'<path d="{path}" fill="none" stroke="{HU_CYAN}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        if stroke_icon
        else f'<path d="{path}" fill="{HU_CYAN}"/>'
    )
    inset = halo + 0.75  # ring stroke is 1.5px, centered on the edge
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}">
  <style>{STYLE_VARS}
    .halo {{ fill: none; stroke: {HU_CYAN}; stroke-opacity: {halo_alpha}; stroke-width: 3; }}
    .b {{ fill: {fill}; stroke: url(#ring); stroke-width: 1.5; }}
    .l {{ font: 700 13px/1 {FONT}; fill: {text}; letter-spacing: .02em; }}
  </style>
  <defs>{RING_GRADIENT}</defs>
  <rect class="halo" x="{halo - 1.5}" y="{halo - 1.5}" width="{w - (halo - 1.5) * 2}" height="{h - (halo - 1.5) * 2}" rx="{(h - (halo - 1.5) * 2) / 2}"/>
  <rect class="b" x="{inset}" y="{inset}" width="{w - inset * 2}" height="{h - inset * 2}" rx="{(h - inset * 2) / 2}"/>
  <g transform="translate({13 + halo},{9 + halo}) scale(0.6)">{icon_svg}</g>
  <text class="l" x="{33 + halo}" y="{20.5 + halo}">{html.escape(label)}</text>
</svg>
'''


# 24x24 line icons used by the header cards and the README section tiles.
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
TILE_COLORS = {
    "theme": "#1650b8", "plug": "#6d28d9", "flow": "#0e7490", "search": "#15803d", "eye": "#a14a06",
    "blocks": "#1650b8", "receipt": "#be185d", "book": "#6d28d9", "vault": "#0e7490", "check": "#15803d",
}
CARDS = [("Themes", "Sage 11 and Gutenberg", "theme"), ("Plugins", "One job each", "plug"), ("Web apps", "Automation and tools", "flow")]


def tile_svg(name: str) -> str:
    color = TILE_COLORS[name]
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">'
        f'<rect x="1" y="1" width="46" height="46" rx="12" fill="#ffffff" stroke="{color}" stroke-width="2"/>'
        f'<path transform="translate(12,12)" d="{LINE_ICONS[name]}" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>\n'
    )


BUTTONS = [
    ("hire", "Hire me", "mail", True),
    ("note", "Write a note", "pen", False),
    ("projects", "Projects", "grid", False),
    ("code", "Code & repos", "code", False),
    ("linkedin", "LinkedIn", "linkedin", False),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "hero.svg").write_text(hero_svg(), encoding="utf-8")
    (OUT / "terminal.svg").write_text(terminal_svg(), encoding="utf-8")
    for slug, label, icon, primary in BUTTONS:
        (OUT / f"btn-{slug}.svg").write_text(button_svg(label, icon, primary), encoding="utf-8")
    for name in LINE_ICONS:
        (OUT / f"icon-{name}.svg").write_text(tile_svg(name), encoding="utf-8")
    print(f"Wrote hero.svg and {len(BUTTONS)} buttons to {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
