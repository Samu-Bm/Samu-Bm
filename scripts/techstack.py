#!/usr/bin/env python3
"""
techstack.py - render the tech-stack.yaml terminal card as a standalone SVG.
Stdlib only; icons are read from scripts/techstack/icons/*.png and embedded as
data URIs so the SVG works on GitHub (an <img> SVG cannot fetch remote files).

    python scripts/techstack.py

Edits: add or reorder the groups below, drop a PNG in scripts/techstack/icons/
and run the script again.
"""

from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ICONS = Path(__file__).resolve().parent / "techstack" / "icons"
OUTPUT = ROOT / "assets/tech-stack.svg"

W, H = 960, 380
PANEL_W, PANEL_H = 440, 124
COL_X = (29, 491)
ROW_Y = (78, 224)
ICON = 38
ICON_GAP = 12

COLORS = {
    "bg": "#0A0F1E",
    "panel": "#0D1628",
    "line": "#25344C",
    "muted": "#8291A8",
    "text": "#F0EBE3",
    "accent": "#D97757",
}

MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

GROUPS = [
    ("stack_tecnologico", [
        ("html5", "HTML"), ("css3", "CSS"), ("javascript", "JavaScript"),
        ("java", "Java"), ("php", "PHP"), ("mysql", "MySQL"),
        ("python", "Python"), ("bash", "Bash"),
    ]),
    ("sistemas_operativos", [
        ("windows8", "Windows"), ("linux", "Linux"),
        ("ubuntu", "Ubuntu"), ("debian", "Debian"),
    ]),
    ("herramientas", [
        ("vscode", "VS Code"), ("eclipse", "Eclipse"),
        ("netbeans", "NetBeans"), ("pycharm", "PyCharm"),
    ]),
    ("diseno_y_edicion", [
        ("photoshop", "Photoshop"), ("figma", "Figma"),
        ("inkscape", "Inkscape"), ("gimp", "GIMP"), ("canva", "Canva"),
    ]),
]


def icon_uri(name: str) -> str:
    data = (ICONS / f"{name}.png").read_bytes()
    return "data:image/png;base64," + base64.b64encode(data).decode()


def panel(x: int, y: int, title: str, items: list[tuple[str, str]]) -> str:
    c = COLORS
    row_w = len(items) * ICON + (len(items) - 1) * ICON_GAP
    start = x + (PANEL_W - row_w) / 2
    names = " · ".join(label for _, label in items)
    parts = [
        f'<rect x="{x}" y="{y}" width="{PANEL_W}" height="{PANEL_H}" rx="9" '
        f'fill="{c["panel"]}" stroke="{c["line"]}" stroke-width="1.5"/>',
        f'<text x="{x + 19}" y="{y + 25}" fill="{c["accent"]}" font-family="{MONO}" '
        f'font-size="14" font-weight="700">❯ {title}</text>',
        f'<text x="{x + PANEL_W - 19}" y="{y + 25}" text-anchor="end" fill="{c["muted"]}" '
        f'font-family="{MONO}" font-size="11">{len(items)} items</text>',
    ]
    for index, (name, _) in enumerate(items):
        px = start + index * (ICON + ICON_GAP)
        parts.append(
            f'<image x="{px:.1f}" y="{y + 38}" width="{ICON}" height="{ICON}" '
            f'xlink:href="{icon_uri(name)}"/>'
        )
    parts.append(
        f'<text x="{x + PANEL_W / 2:.1f}" y="{y + 100}" text-anchor="middle" '
        f'fill="{c["muted"]}" font-family="{MONO}" font-size="11">{names}</text>'
    )
    return "".join(parts)


def main() -> None:
    c = COLORS
    total = sum(len(items) for _, items in GROUPS)
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" '
        'xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        'aria-labelledby="title desc">',
        '<title id="title">Stack técnico de Samuel</title>',
        '<desc id="desc">Tarjeta terminal con el stack tecnológico, los sistemas '
        'operativos, las herramientas y el software de diseño de Samuel.</desc>',
        f'<rect width="{W}" height="{H}" rx="18" fill="{c["bg"]}"/>',
        f'<rect x="9" y="9" width="{W - 18}" height="{H - 18}" rx="13" fill="none" '
        f'stroke="{c["line"]}" stroke-width="2"/>',
        f'<circle cx="35" cy="35" r="5" fill="#FF5F57"/>'
        f'<circle cx="54" cy="35" r="5" fill="#FEBC2E"/>'
        f'<circle cx="73" cy="35" r="5" fill="#28C840"/>',
        f'<text x="98" y="41" fill="{c["muted"]}" font-family="{MONO}" '
        f'font-size="15">Samu-Bm  ·  tech-stack.yaml  ·  {total} skills</text>',
        f'<path d="M29 58H{W - 29}" stroke="{c["line"]}"/>',
    ]
    for index, (title, items) in enumerate(GROUPS):
        x = COL_X[index % 2]
        y = ROW_Y[index // 2]
        parts.append(panel(x, y, title, items))
    parts.append("</svg>")

    svg = "".join(parts)
    OUTPUT.write_text(svg, encoding="utf-8")
    print(f"{OUTPUT.relative_to(ROOT)}: {len(svg.encode()):,} bytes, {total} icons")


if __name__ == "__main__":
    main()
