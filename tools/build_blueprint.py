#!/usr/bin/env python3
"""Blueprint-style project cards and link button for the profile README.

The README header, section headings and activity panel are served live by
GitSkins (Blueprint CAD skin). Its project cards read the GitHub repo
description, so these local cards carry the hand-written descriptions in the
same visual style, in a dark and a light variant.

    python3 tools/build_blueprint.py
"""
import os
from build_assets import CARDS, esc

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "blueprint")
MONO = '"JetBrains Mono", "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace'
SANS = '"Inter Tight", -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif'

MODES = {
    "dark": dict(bg="#0A1E38", edge="#5EA8F0", grid="#1B4272", accent="#38BDF8",
                 on_accent="#07162A", title="#ECF5FF", body="#B3D4F7", meta="#72A2D4",
                 well="#07162B"),
    "light": dict(bg="#F4F7FB", edge="#0E2A4D", grid="#C6D8ED", accent="#1D5BB8",
                  on_accent="#F4F7FB", title="#0C2340", body="#2C4C74", meta="#567499",
                  well="#EDF3FA"),
}


def card(i, name, lang, desc, metric, mode):
    c = MODES[mode]
    w, h = 417, 198
    label = f"{name}: {' '.join(desc)} ({lang}, {metric})"
    lines = "\n".join(
        f'  <text x="16" y="{88 + 17 * n}" font-family=\'{SANS}\' font-size="12" fill="{c["body"]}">{esc(t)}</text>'
        for n, t in enumerate(desc))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
  <title>{esc(label)}</title>
  <defs>
    <pattern id="grid-{i}-{mode}" width="12" height="12" patternUnits="userSpaceOnUse">
      <path d="M 12 0 L 0 0 0 12" fill="none" stroke="{c["grid"]}" stroke-opacity="0.45" stroke-width="0.6"/>
    </pattern>
  </defs>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" fill="{c["bg"]}" stroke="{c["edge"]}" stroke-width="1.1"/>
  <rect x="1" y="1" width="{w-2}" height="{h-2}" fill="url(#grid-{i}-{mode})"/>
  <polygon points="19,12 88,12 88,27 83,32 14,32 14,17" fill="{c["accent"]}"/>
  <text x="51" y="25.5" text-anchor="middle" font-family='{MONO}' font-size="9.5" font-weight="700" fill="{c["on_accent"]}">DWG-{i+1:02d}</text>
  <text x="403" y="25.5" text-anchor="end" font-family='{MONO}' font-size="9.5" fill="{c["meta"]}">{esc(lang)}</text>
  <text x="16" y="62" font-family='{SANS}' font-size="18.5" font-weight="800" fill="{c["title"]}">{esc(name)}</text>
{lines}
  <rect x="322" y="52" width="78" height="68" fill="{c["well"]}" stroke="{c["edge"]}" stroke-width="1"/>
  <circle cx="361" cy="86" r="20" fill="none" stroke="{c["accent"]}" stroke-width="1.2"/>
  <rect x="347" y="72" width="28" height="28" fill="none" stroke="{c["edge"]}" stroke-dasharray="2 2" stroke-width="1"/>
  <circle cx="361" cy="86" r="4" fill="{c["accent"]}"/>
  <line x1="14" y1="152" x2="403" y2="152" stroke="{c["grid"]}" stroke-dasharray="3 3" stroke-width="0.9"/>
  <text x="16" y="176" font-family='{MONO}' font-size="10.5" fill="{c["meta"]}">{esc(metric)}</text>
</svg>
'''


def button(text, mode):
    c = MODES[mode]
    w = round(len(text) * 6.7 + 41)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="32" viewBox="0 0 {w} 32" role="img" aria-label="{esc(text)}">
  <polygon points="6.5,0.5 {w-0.5},0.5 {w-0.5},25.5 {w-6.5},31.5 0.5,31.5 0.5,6.5" fill="{c["accent"]}" stroke="{c["edge"]}" stroke-width="1"/>
  <text x="{w/2}" y="20" text-anchor="middle" font-family='{MONO}' font-size="11" font-weight="700" fill="{c["on_accent"]}">{esc(text)}</text>
</svg>
'''


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"assets/blueprint/{rel}  {len(content.encode())}B")


if __name__ == "__main__":
    for mode in MODES:
        for i, (name, lang, _color, desc, metric) in enumerate(CARDS):
            write(f"{mode}/{name}.svg", card(i, name, lang, desc, metric, mode))
        write(f"{mode}/linkedin.svg", button("LinkedIn", mode))
