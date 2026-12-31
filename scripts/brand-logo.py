#!/usr/bin/env python3
"""Writes the Plainspoke logo SVGs to docs/brand/logo. Run from the repo root: python3 scripts/brand-logo.py

The mark tells the product in one picture: the red-pen bird bends to the page and its pen-nib beak
ends a red line that strikes out a grey line of filler. Flat shapes, two colours on paper, so it
still reads at 16px. Colours are the site's (DESIGN.md): pen red, ink, and the wing red.
"""
import sys

INK, PEN, WING, PAPER, GREY = "#1A2029", "#D02D27", "#9C1B18", "#FEFBF6", "#C9C3B8"


def nib(cx, cy, angle, length, width):
    """A pen nib pointing left before rotation: ink body, a paper slit and its breather hole."""
    l, w = length, width
    body = (f'<path d="M0 {-w / 2} C{-l * 0.35} {-w * 0.42} {-l * 0.75} {-w * 0.18} {-l} 0 '
            f'C{-l * 0.75} {w * 0.18} {-l * 0.35} {w * 0.42} 0 {w / 2} Z" fill="{INK}"/>')
    slit = f'<path d="M{-l + 10} 0 H{-l * 0.42}" stroke="{PAPER}" stroke-width="5" stroke-linecap="round"/>'
    hole = f'<circle cx="{-l * 0.36}" cy="0" r="7" fill="{PAPER}"/>'
    return f'<g transform="translate({cx} {cy}) rotate({angle})">{body}{slit}{hole}</g>'


def crest(x, y, scale):
    quills = ('<path d="M0 0 C-4 -16 0 -28 8 -36"/><path d="M14 0 C16 -14 26 -24 40 -26"/>'
              '<path d="M26 6 C36 -4 48 -8 60 -4"/>')
    tips = '<circle cx="9" cy="-38" r="7"/><circle cx="42" cy="-26" r="7"/><circle cx="62" cy="-3" r="7"/>'
    return (f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{INK}" stroke-width="9" '
            f'stroke-linecap="round">{quills}</g><g transform="translate({x} {y}) scale({scale})" fill="{INK}">{tips}</g>')


def eye(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="14" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="{x - 4}" cy="{y + 1}" r="7.5" fill="{INK}"/>')


def bird():
    """The bird alone, in the 256 grid. Its nib tip sits at about (90, 205)."""
    return (f'<path d="M206 98 L244 52 L240 80 L256 96 L214 120 Z" fill="{WING}"/>'
            + crest(150, 66, 0.95)
            + f'<circle cx="172" cy="132" r="62" fill="{PEN}"/>'
            + f'<path d="M172 142 C188 128 212 134 216 154 C200 170 178 166 172 142 Z" fill="{WING}"/>'
            + nib(146, 160, -38, 72, 50) + eye(150, 122))


def struck_line():
    """The grey line of filler, struck in red up to the nib."""
    return (f'<path d="M34 206 H128" stroke="{GREY}" stroke-width="20" stroke-linecap="round"/>'
            f'<path d="M26 205 C64 199 100 203 126 208" stroke="{PEN}" stroke-width="10" stroke-linecap="round" fill="none"/>')


def svg(inner, view="0 0 256 256"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" role="img" aria-label="Plainspoke">'
            f'<title>Plainspoke</title>{inner}</svg>\n')


def main(out):
    mark = struck_line() + bird()
    files = {
        # On its own paper tile: favicon, app icon, avatars, dark backgrounds.
        "plainspoke-icon.svg": svg(f'<rect width="256" height="256" rx="56" fill="{PAPER}"/>' + mark),
        # Full-bleed square, for places that round the corners themselves (iOS home screen).
        "plainspoke-icon-square.svg": svg(f'<rect width="256" height="256" fill="{PAPER}"/>' + mark),
        # The mark with no ground, for light pages.
        "plainspoke-mark.svg": svg(mark, "20 14 240 216"),
        # The bird without its line, to set at the end of a written word.
        "plainspoke-bird.svg": svg(bird(), "80 14 180 206"),
    }
    for name, text in files.items():
        with open(f"{out}/{name}", "w") as f:
            f.write(text)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "docs/brand/logo")
