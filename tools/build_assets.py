#!/usr/bin/env python3
"""Builds every SVG in assets/ for the jerungpyro profile README.

GitHub shows README images through a proxy that drops scripts and outside
references, so each SVG is self-contained: inline CSS, system fonts, no links.
Edit the content below and run `python tools/build_assets.py`, then
`python tools/check_profile.py`.

Stdlib only.
"""
import math
import pathlib
from html import escape

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"

# Palette: one ground, one panel, one hairline, two inks, one accent.
GROUND = "#0E0F11"
PANEL = "#15171A"
LINE = "#2A2D31"
STEEL = "#8B929B"
CHALK = "#ECEAE5"
EMBER = "#FF5A1F"
PALETTE = [GROUND, PANEL, LINE, STEEL, CHALK, EMBER]

SANS = "'Segoe UI Variable Display', 'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, Menlo, monospace"
MONO_EM = 0.6  # every mono font in the stack is 0.6em wide, so mono text can be measured
RADIUS = 12    # panels and buttons; tags are full pills

# Glyphs from Tabler Icons 3.61.0 (MIT), outline set, 24x24 grid.
ICONS = {
    "linkedin": ["M8 11v5", "M8 8v.01", "M12 16v-5", "M16 16v-3a2 2 0 1 0 -4 0",
                 "M3 7a4 4 0 0 1 4 -4h10a4 4 0 0 1 4 4v10a4 4 0 0 1 -4 4h-10a4 4 0 0 1 -4 -4l0 -10"],
    "instagram": ["M3 7a4 4 0 0 1 4 -4h10a4 4 0 0 1 4 4v10a4 4 0 0 1 -4 4h-10a4 4 0 0 1 -4 -4l0 -10",
                  "M8.5 12a3.5 3.5 0 1 0 7 0a3.5 3.5 0 0 0 -7 0", "M17 7v.01"],
    "email": ["M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10",
              "M3 7l9 6l9 -6"],
    "arrow": ["M17 7l-10 10", "M8 7l9 0l0 9"],
}

LINKS = [
    ("linkedin", "LinkedIn"),
    ("instagram", "Instagram"),
    ("email", "Email"),
]

WORK = [
    ("resq", "CampusResQ",
     "Campus issue reporting with photo uploads, GPS-tagged reports, role-based access and real-time status tracking.",
     ["Flutter", "Firebase", "Google Maps"]),
    ("foodtruck", "FoodTruck Finder",
     "Crowdsourced food truck discovery, with an admin web panel for submitting, verifying and managing locations live.",
     ["Flutter", "Firebase", "Cloud"]),
    ("taskmanager", "Task Manager",
     "Full-stack task management: a Flutter app, a Laravel backend and a web dashboard, with priorities and due dates.",
     ["Flutter", "Laravel", "MySQL", "REST"]),
]

STACK = [
    ("Languages", ["TypeScript", "JavaScript", "Dart", "Python", "PHP", "Java", "Kotlin", "C++", "HTML"]),
    ("Frameworks and tools", ["React", "FastAPI", "Flutter", "Capacitor", "Laravel", "Firebase",
                              "MySQL", "REST APIs", "Google Maps Platform"]),
    ("Focus", ["Mobile and web platforms", "Backend systems", "Application security"]),
]

REDUCED_MOTION = """    @media (prefers-reduced-motion: reduce) {
      * { animation: none !important; }
    }"""


def icon(name, x, y, size, colour, width=2):
    scale = size / 24
    paths = "".join(f'<path d="{d}"/>' for d in ICONS[name])
    return (f'<g transform="translate({x} {y}) scale({scale:.3f})" fill="none" stroke="{colour}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{paths}</g>')


def panel(width, height):
    return (f'<rect width="{width}" height="{height}" rx="{RADIUS}" fill="{PANEL}"/>\n'
            f'  <rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="{RADIUS - .5}" '
            f'fill="none" stroke="{LINE}"/>')


def wrap(text, max_chars):
    lines, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > max_chars:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    lines.append(line)
    return lines


def pill(x, y, label, size, height):
    text_w = round(len(label) * size * MONO_EM)
    width = text_w + 2 * round(size * 0.9)
    svg = (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{height / 2}" fill="{GROUND}" stroke="{LINE}"/>'
           f'<text x="{x + width / 2}" y="{y + height / 2 + size * 0.36:.1f}" text-anchor="middle" '
           f'font-size="{size}" textLength="{text_w}" lengthAdjust="spacing">{escape(label)}</text>')
    return svg, width


def polar(cx, cy, r, degrees):
    """A point at `degrees` clockwise from straight up."""
    a = math.radians(degrees)
    return cx + r * math.sin(a), cy - r * math.cos(a)


def hero():
    w, h = 1200, 300
    cx, cy, r = 980, 150, 108
    sweep_s = 6

    rings = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="none" stroke="{LINE}"/>' for rr in (r / 3, 2 * r / 3)
    ) + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{STEEL}" stroke-opacity=".45"/>'
    axes = (f'<path d="M {cx - r} {cy} H {cx + r} M {cx} {cy - r} V {cy + r}" stroke="{LINE}"/>')

    ticks = []
    for deg in range(0, 360, 5):
        long = deg % 30 == 0
        x1, y1 = polar(cx, cy, r + 5, deg)
        x2, y2 = polar(cx, cy, r + (12 if long else 8), deg)
        ticks.append(f'<path d="M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}" stroke-opacity="{.7 if long else .35}"/>')
    ticks_svg = f'<g stroke="{STEEL}">{"".join(ticks)}</g>'

    # The sweep: a fading 60-degree trail behind a bright leading edge, drawn pointing up.
    trail = []
    steps = 20
    for k in range(steps):
        a1, a2 = -3 * k, -3 * (k + 1)
        x1, y1 = polar(cx, cy, r, a1)
        x2, y2 = polar(cx, cy, r, a2)
        opacity = 0.34 * (1 - k / steps)
        trail.append(f'<path d="M {cx} {cy} L {x1:.1f} {y1:.1f} A {r} {r} 0 0 0 {x2:.1f} {y2:.1f} Z" '
                     f'fill-opacity="{opacity:.3f}"/>')
    sweep = (f'<g class="sweep" fill="{EMBER}">{"".join(trail)}'
             f'<path d="M {cx} {cy} V {cy - r}" stroke="{EMBER}" stroke-width="2"/></g>')

    # Contacts light up as the sweep passes over them: the delay puts each
    # one's flash at the moment the leading edge reaches its bearing.
    contacts = []
    for dist, bearing in ((80, 48), (44, 132), (94, 208), (64, 292), (100, 336)):
        x, y = polar(cx, cy, dist, bearing)
        delay = bearing / 360 * sweep_s - sweep_s
        contacts.append(f'<circle class="blip" style="animation-delay:{delay:.2f}s" cx="{x:.1f}" cy="{y:.1f}" r="3"/>')
    contacts_svg = f'<g fill="{CHALK}">{"".join(contacts)}</g>'

    # The tracked contact: a fin (jerung), held in a pulsing lock ring.
    fx, fy = polar(cx, cy, 62, 236)
    fin = (f'<g class="drift">'
           f'<circle class="lock" cx="{fx:.1f}" cy="{fy:.1f}" r="12" fill="none" stroke="{EMBER}" stroke-width="1.5"/>'
           f'<path d="M {fx - 11:.1f} {fy + 5:.1f} Q {fx - 1:.1f} {fy - 2:.1f} {fx + 3:.1f} {fy - 13:.1f} '
           f'Q {fx + 4:.1f} {fy - 1:.1f} {fx + 12:.1f} {fy + 5:.1f} Z" fill="{EMBER}"/>'
           f'<path d="M {fx - 18:.1f} {fy + 5.5:.1f} H {fx + 19:.1f}" stroke="{CHALK}" stroke-opacity=".55" '
           f'stroke-width="1.5" stroke-linecap="round"/></g>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img" aria-labelledby="t d">
  <title id="t">jerungpyro, software engineer</title>
  <desc id="d">The name jerungpyro beside a sonar scope whose sweep lights up contacts and tracks a shark fin. Software engineer. Mobile, backend, security. I ship things that people actually use.</desc>
  <style>
    /* Motion is CSS so reduced motion can stop it; each element's resting
       style is its finished state, so a still render is a complete picture. */
    .sweep {{ transform-origin: {cx}px {cy}px; animation: turn {sweep_s}s linear infinite; }}
    @keyframes turn {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    .blip {{ opacity: .55; transform-box: fill-box; transform-origin: center; animation: ping {sweep_s}s ease-out infinite; }}
    @keyframes ping {{ 0% {{ opacity: 1; transform: scale(1.7); }} 55%, 100% {{ opacity: .14; transform: scale(1); }} }}
    .lock {{ transform-box: fill-box; transform-origin: center; animation: lock 2.4s ease-out infinite; }}
    @keyframes lock {{ from {{ opacity: .9; transform: scale(.6); }} to {{ opacity: 0; transform: scale(1.9); }} }}
    .drift {{ animation: drift 14s ease-in-out infinite alternate; }}
    @keyframes drift {{ from {{ transform: translate(-8px, 4px); }} to {{ transform: translate(10px, -6px); }} }}
    .rise {{ animation: rise 1s cubic-bezier(.16, 1, .3, 1) both; }}
    .rise.d1 {{ animation-delay: .2s; }}
    .rise.d2 {{ animation-delay: .35s; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(16px); }} }}
{REDUCED_MOTION}
  </style>
  <rect width="{w}" height="{h}" rx="{RADIUS}" fill="{GROUND}"/>
  <rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{RADIUS - .5}" fill="none" stroke="{LINE}"/>

  <g font-family="{SANS}">
    <text class="rise" x="64" y="148" font-size="78" font-weight="700" textLength="412" lengthAdjust="spacing"><tspan fill="{CHALK}">jerung</tspan><tspan fill="{EMBER}">pyro</tspan></text>
    <text class="rise d1" x="67" y="196" font-size="21" fill="{STEEL}">Software engineer. Mobile, backend, security.</text>
    <text class="rise d2" x="67" y="226" font-size="21" fill="{CHALK}">I ship things that people actually use.</text>
  </g>

  <g>
    {rings}
    {axes}
    {ticks_svg}
    {sweep}
    {contacts_svg}
    {fin}
    <circle cx="{cx}" cy="{cy}" r="3" fill="{CHALK}"/>
  </g>
</svg>
'''
    write("hero.svg", svg)


def link_button(key, label):
    size, height = 14, 36
    text_w = round(len(label) * size * 0.5)
    width = 14 + 18 + 9 + text_w + 10 + 12 + 14
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{label}">
  <title>{label}</title>
  {panel(width, height)}
  {icon(key, 14, 9, 18, CHALK)}
  <text x="41" y="{height / 2 + 5}" fill="{CHALK}" font-size="{size}" font-weight="600" font-family="{SANS}"
        textLength="{text_w}" lengthAdjust="spacing">{label}</text>
  {icon("arrow", width - 26, 12, 12, EMBER)}
</svg>
'''
    write(f"link-{key}.svg", svg)


def work_card(key, name, description, tags):
    w = 1200
    desc_size, line_gap = 21, 30
    lines = wrap(description, 84)
    desc_top = 100
    tags_y = desc_top + (len(lines) - 1) * line_gap + 24
    h = tags_y + 32 + 32
    desc = "\n    ".join(
        f'<text x="40" y="{desc_top + i * line_gap}">{escape(line)}</text>' for i, line in enumerate(lines)
    )
    pills, x = [], 40
    for tag in tags:
        svg, width = pill(x, tags_y, tag, 15, 32)
        pills.append(svg)
        x += width + 8
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img" aria-labelledby="t d">
  <title id="t">{escape(name)}</title>
  <desc id="d">{escape(description)} Built with {escape(", ".join(tags))}.</desc>
  {panel(w, h)}
  <text x="40" y="60" fill="{CHALK}" font-size="34" font-weight="700" font-family="{SANS}">{escape(name)}</text>
  {icon("arrow", w - 60, 32, 22, EMBER)}
  <g fill="{STEEL}" font-size="{desc_size}" font-family="{SANS}">
    {desc}
  </g>
  <g fill="{CHALK}" font-family="{MONO}">
    {"".join(pills)}
  </g>
</svg>
'''
    write(f"work-{key}.svg", svg)


def stack():
    w = 1200
    size, chip_h, gap, row_gap = 16, 34, 8, 8
    left, right = 40, w - 40
    rows, y = [], 40
    for label, items in STACK:
        # Label above its chips, so a long label never runs into them.
        rows.append(f'<text x="{left}" y="{y + 18}" fill="{CHALK}" font-size="19" font-weight="600" '
                    f'font-family="{SANS}">{escape(label)}</text>')
        y += 32
        x = left
        chips = []
        for item in items:
            width = round(len(item) * size * MONO_EM) + 2 * round(size * 0.9)
            if x + width > right:
                x = left
                y += chip_h + row_gap
            svg, width = pill(x, y, item, size, chip_h)
            chips.append(svg)
            x += width + gap
        rows.append(f'<g fill="{STEEL}" font-family="{MONO}">{"".join(chips)}</g>')
        y += chip_h + 26
    h = y - 26 + 40
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" role="img" aria-labelledby="t d">
  <title id="t">What I build with</title>
  <desc id="d">{escape(". ".join(f"{label}: {', '.join(items)}" for label, items in STACK))}.</desc>
  {panel(w, h)}
  {"".join(rows)}
</svg>
'''
    write("stack.svg", svg)


def write(name, svg):
    (ASSETS / name).write_text(svg, encoding="utf-8", newline="\n")
    print(f"wrote assets/{name}")


def main():
    ASSETS.mkdir(exist_ok=True)
    hero()
    for key, label in LINKS:
        link_button(key, label)
    for card in WORK:
        work_card(*card)
    stack()


if __name__ == "__main__":
    main()
