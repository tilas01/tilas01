#!/usr/bin/env python3
"""Turn the cards from github-readme-stats-action into one pixel art banner.

The action does the data work: it queries the GitHub API and writes a stats
card and a top languages card as SVG. I read the numbers back out of those two
files and draw them again as a single pixel art banner, so my summary and my
languages sit side by side in the same style as my VeilVoice icon.

The banner has no background. It is drawn twice, once for GitHub's light theme
and once for the dark theme, and the README picks the right one.

Standard library only:
    python3 scripts/banner.py STATS_SVG LANGS_SVG OUT_DIR
"""

import datetime
import html
import re
import sys
from pathlib import Path

# --- 5x7 pixel font -------------------------------------------------------
FONT = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["01110", "00100", "00100", "00100", "00100", "00100", "01110"],
    "J": ["00111", "00010", "00010", "00010", "00010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "10001", "11001", "10101", "10011", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "10101", "01010"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    " ": ["00000"] * 7,
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    ",": ["00000", "00000", "00000", "00000", "01100", "00100", "01000"],
    "%": ["11000", "11001", "00010", "00100", "01000", "10011", "00011"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "+": ["00000", "00100", "00100", "11111", "00100", "00100", "00000"],
    "#": ["01010", "01010", "11111", "01010", "11111", "01010", "01010"],
    "/": ["00001", "00001", "00010", "00100", "01000", "10000", "10000"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
    "'": ["00100", "00100", "01000", "00000", "00000", "00000", "00000"],
    "(": ["00010", "00100", "01000", "01000", "01000", "00100", "00010"],
    ")": ["01000", "00100", "00010", "00010", "00010", "00100", "01000"],
    "_": ["00000", "00000", "00000", "00000", "00000", "00000", "11111"],
    "?": ["01110", "10001", "00001", "00010", "00100", "00000", "00100"],
}
GLYPH_W, GLYPH_H, ADVANCE = 5, 7, 6

# --- 7x7 icons, one per stat ----------------------------------------------
ICONS = {
    "stars": ["0001000", "0001000", "1111111", "0111110", "0011100", "0110110", "1100011"],
    "commits": ["0000000", "0011100", "0100010", "1100011", "0100010", "0011100", "0000000"],
    "prs": ["0100000", "1110010", "0100010", "0100010", "0100010", "0100111", "0000010"],
    "prs_merged": ["1000001", "1000001", "1000001", "1000010", "1001100", "1110000", "1000000"],
    "issues": ["0011100", "0100010", "1000001", "1001001", "1000001", "0100010", "0011100"],
    "contribs": ["1111111", "1000001", "1001001", "1011101", "1001001", "1000001", "1111111"],
}

STATS = [
    ("stars", "STARS"),
    ("commits", "COMMITS"),
    ("prs", "PULL REQUESTS"),
    ("prs_merged", "MERGED PRS"),
    ("issues", "ISSUES"),
    ("contribs", "CONTRIBUTED TO"),
]

# Colours: GitHub's own text colours for each theme, and the blue and purple
# of the VeilVoice icon, darkened for the light theme so they stay readable.
THEMES = {
    "dark": {
        "text": "#e6edf3",
        "muted": "#9198a1",
        "line": "#3d444d",
        "blue": "#7aa2f7",
        "purple": "#bb9af7",
    },
    "light": {
        "text": "#1f2328",
        "muted": "#59636e",
        "line": "#d1d9e0",
        "blue": "#2f5fd0",
        "purple": "#7c4ddb",
    },
}

SCALE = 3  # screen pixels per art pixel
WIDTH, HEIGHT = 280, 118
COL_W = 124
LEFT_X, RIGHT_X = 8, 148


class Canvas:
    def __init__(self, width=WIDTH, height=HEIGHT):
        self.width, self.height = width, height
        self.runs = []  # (x, y, w, h, colour)

    def rect(self, x, y, w, h, colour):
        if w > 0 and h > 0:
            self.runs.append((x, y, w, h, colour))

    def bitmap(self, rows, x0, y0, colour):
        for dy, row in enumerate(rows):
            dx = 0
            while dx < len(row):
                if row[dx] == "1":
                    start = dx
                    while dx < len(row) and row[dx] == "1":
                        dx += 1
                    self.rect(x0 + start, y0 + dy, dx - start, 1, colour)
                else:
                    dx += 1

    def text(self, string, x0, y0, colour):
        x = x0
        for ch in string.upper():
            self.bitmap(FONT.get(ch, FONT["?"]), x, y0, colour)
            x += ADVANCE
        return x

    def svg(self, title):
        out = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width * SCALE}" '
            f'height="{self.height * SCALE}" viewBox="0 0 {self.width} {self.height}" '
            f'shape-rendering="crispEdges" role="img" aria-labelledby="t">',
            f"<title id=\"t\">{html.escape(title)}</title>",
        ]
        # One path per colour keeps the file small.
        paths = {}
        for x, y, w, h, colour in self.runs:
            paths.setdefault(colour, []).append(f"M{x} {y}h{w}v{h}h-{w}z")
        for colour, parts in paths.items():
            out.append(f'<path fill="{colour}" d="{"".join(parts)}"/>')
        out.append("</svg>")
        return "\n".join(out) + "\n"


def text_width(string):
    return len(string) * ADVANCE - 1 if string else 0


def fit(string, width):
    while string and text_width(string) > width:
        string = string[:-1]
    return string


def read_stats(path):
    svg = Path(path).read_text(encoding="utf-8")
    found = dict(re.findall(r'data-testid="(\w+)"\s*>\s*([^<]+?)\s*<', svg))
    stats = {}
    for key, _ in STATS:
        if key not in found:
            sys.exit(f"{path}: no value for {key!r}, the card may be an error card")
        stats[key] = html.unescape(found[key])
    return stats


def read_languages(path):
    svg = Path(path).read_text(encoding="utf-8")
    items = re.findall(
        r'<circle[^>]*fill="(#[0-9a-fA-F]{3,8})"[^>]*/>\s*'
        r'<text data-testid="lang-name"[^>]*>\s*([^<]+?)\s*</text>',
        svg,
    )
    langs = []
    for colour, label in items:
        name, _, pct = html.unescape(label).rpartition(" ")
        langs.append((name, float(pct.rstrip("%")), colour))
    if not langs:
        sys.exit(f"{path}: no languages found, the card may be an error card")
    langs.sort(key=lambda item: -item[1])
    return langs


def draw(stats, langs, theme, updated):
    c = Canvas()
    t = THEMES[theme]

    # Headings, each with a short accent underline.
    c.text("GITHUB SUMMARY", LEFT_X, 4, t["blue"])
    c.text("MOST USED LANGUAGES", RIGHT_X, 4, t["purple"])
    c.rect(LEFT_X, 14, COL_W, 1, t["line"])
    c.rect(LEFT_X, 14, 16, 1, t["blue"])
    c.rect(RIGHT_X, 14, COL_W, 1, t["line"])
    c.rect(RIGHT_X, 14, 16, 1, t["purple"])

    # Dotted divider between the two halves.
    for y in range(4, 104, 3):
        c.rect(140, y, 1, 1, t["line"])

    # Left: one row per stat.
    for i, (key, label) in enumerate(STATS):
        y = 22 + i * 13
        value = stats[key]
        c.bitmap(ICONS[key], LEFT_X, y, t["blue"])
        value_x = LEFT_X + COL_W - text_width(value)
        c.text(fit(label, value_x - LEFT_X - 16), LEFT_X + 11, y, t["muted"])
        c.text(value, value_x, y, t["text"])

    # Right: a stacked bar, then one row per language.
    shown = langs[:6]
    total = sum(p for _, p, _ in shown) or 1
    x = RIGHT_X
    for j, (_, pct, colour) in enumerate(shown):
        end = RIGHT_X + COL_W if j == len(shown) - 1 else RIGHT_X + round(
            COL_W * sum(p for _, p, _ in shown[: j + 1]) / total
        )
        c.rect(x, 22, max(end - x - 1, 1), 5, colour)
        x = end
    for i, (name, pct, colour) in enumerate(shown):
        y = 35 + i * 11
        value = f"{pct:.1f}%"
        value_x = RIGHT_X + COL_W - text_width(value)
        c.rect(RIGHT_X, y + 1, 5, 5, colour)
        c.text(fit(name, value_x - RIGHT_X - 14), RIGHT_X + 9, y, t["muted"])
        c.text(value, value_x, y, t["text"])

    stamp = "UPDATED " + updated
    c.text(stamp, WIDTH - 8 - text_width(stamp), 108, t["muted"])

    title = "GitHub summary and most used languages for tilas01"
    return c.svg(title)


INDEX = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>tilas01</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body { margin: 2rem auto; max-width: 860px; padding: 0 1rem; background: #fff; }
  @media (prefers-color-scheme: dark) { body { background: #0d1117; } }
  img { width: 100%; height: auto; }
</style>
<a href="https://github.com/tilas01">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="summary-dark.svg">
    <img src="summary-light.svg" alt="GitHub summary and most used languages for tilas01">
  </picture>
</a>
"""


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    stats = read_stats(sys.argv[1])
    langs = read_languages(sys.argv[2])
    out = Path(sys.argv[3])
    out.mkdir(parents=True, exist_ok=True)
    updated = datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y %H:%M UTC").upper()
    for theme in THEMES:
        (out / f"summary-{theme}.svg").write_text(draw(stats, langs, theme, updated), encoding="utf-8")
    (out / "index.html").write_text(INDEX, encoding="utf-8")
    print(f"wrote summary-dark.svg and summary-light.svg to {out}")


if __name__ == "__main__":
    main()
