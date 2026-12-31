#!/usr/bin/env python3
# Writes docs/brand/logo/*.svg. Run from the repo root: python3 scripts/brand-logo.py
# Builds the Plainspoke bird logo SVGs from the approved BirdArt geometry (frontend/features/bird/BirdArt.tsx).
INK, PEN, WING, SHEET, PAPER = "#1A2029", "#D02D27", "#9C1B18", "#FEFBF6", "#F9F5ED"

def printed(d, fill, sw=4, off=4):
    return (f'<path d="{d}" fill="{fill}"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" transform="translate({off} -{off})"/>')

def line(d, w=5, c=INK):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

BODY = "M-50 -92 C-52 -124 -22 -142 4 -138 C40 -133 62 -104 62 -72 C62 -38 38 -16 4 -16 C-30 -16 -48 -44 -50 -92 Z"

def bird(legs=True, sw=4, crest_w=5, eye_w=3):
    parts = []
    if legs:
        parts.append(line("M-2 -84 L7 -42 L-4 -3 M-17 0 L-4 -3 L7 0 M22 -84 L31 -42 L24 -3 M11 0 L24 -3 L35 0", 5))
        parts.append(f'<path transform="translate(0 -54)" d="M-22 -44 L42 -44 L30 -6 L-8 -6 Z" fill="{INK}"/>')
    b = []
    b.append(printed("M50 -88 L138 -112 L118 -94 L132 -80 L56 -56 Z", WING, sw))
    b.append(line("M0 -134 C-6 -156 0 -172 12 -184 M10 -135 C12 -154 24 -168 42 -172 M20 -132 C30 -146 46 -152 62 -148", crest_w))
    b += [f'<circle cx="13" cy="-186" r="6.5" fill="{INK}"/>', f'<circle cx="45" cy="-172" r="6.5" fill="{INK}"/>', f'<circle cx="65" cy="-147" r="6.5" fill="{INK}"/>']
    b.append(printed(BODY, PEN, sw))
    b.append(printed("M-4 -84 C16 -96 44 -86 48 -58 C28 -40 2 -48 -4 -84 Z", WING, sw))
    # Pen-nib beak: ink nib, a paper slit and its breather hole.
    b.append(f'<path d="M-42 -108 L-60 -108 C-76 -105 -88 -92 -104 -80 C-88 -76 -76 -70 -60 -70 L-42 -72 Z" fill="{INK}"/>')
    b.append(line("M-98 -81 L-72 -87", 2.5, SHEET))
    b.append(f'<circle cx="-69" cy="-88" r="4" fill="{SHEET}"/>')
    b.append(line("M-52 -106 L-52 -73", 3, SHEET))
    b.append(f'<circle cx="-20" cy="-104" r="13" fill="{SHEET}" stroke="{INK}" stroke-width="{eye_w}"/>')
    b.append(f'<circle cx="-23.6" cy="-102.4" r="6.2" fill="{INK}"/>')
    b.append(line("M-37 -127 L-10 -122", 5))
    parts.append(f'<g transform="translate(0 -54)">{"".join(b)}</g>')
    return "".join(parts)

def svg(view, inner, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{inner}</svg>\n')

# 1. The full bird, standing, on a transparent ground: README, docs, social.
open("docs/brand/logo/plainspoke-bird.svg", "w").write(svg("-118 -256 270 270", bird(), "Plainspoke"))

# 2. The app icon: the bird without legs on a paper tile, bolder lines so it reads at 16-32px.
tile = (f'<rect x="-128" y="-128" width="256" height="256" rx="56" fill="{PAPER}"/>'
        f'<rect x="-124" y="-124" width="248" height="248" rx="52" fill="none" stroke="{INK}" stroke-width="8"/>'
        f'<g transform="translate(-15.6 133.6) scale(0.82)">{bird(legs=False, sw=7, crest_w=8, eye_w=5)}</g>')
open("docs/brand/logo/plainspoke-icon.svg", "w").write(svg("-128 -128 256 256", tile, "Plainspoke"))
print("ok")
