#!/usr/bin/env python3
"""Plainspoke logo: the red-pen bird writing on a ruled sheet (shapes from frontend/features/bird)."""
import math, sys
INK, PEN, WING, SHEET, RULE, PENCIL = "#1A2029", "#D02D27", "#9C1B18", "#FEFBF6", "#E2DDD3", "#B9B4AA"

def printed(d, fill, sw):
    return (f'<path d="{d}" fill="{fill}"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round" transform="translate({sw} -{sw})"/>')

def line(d, w, c=INK):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def r(v): return round(v, 1)

def pose_legs(crouch, drop):
    y = drop * crouch - 54 * (1 - crouch)
    lerp = lambda a, b, t: a + (b - a) * t
    def leg(hip, foot):
        top = (hip, y - 30); knee = (lerp(hip + 9, hip + 26, crouch), lerp(-42, -24, crouch))
        ankle = (foot, -3); toe = (foot - 13, 0); heel = (foot + 11, 0)
        p = lambda q: f"{r(q[0])} {r(q[1])}"
        return f"M{p(top)} L{p(knee)} L{p(ankle)} M{p(toe)} L{p(ankle)} L{p(heel)}"
    return y, leg(-2, -4) + " " + leg(22, 24)

def writing_bird(sw=4, legw=5, crest_w=5, crouch=1.0, drop=4, lean=None):
    """The bird bent down to write: the same pose the site uses (crouch 1), nib tip on y = 0."""
    y, legs = pose_legs(crouch, drop)
    lean = -45 * crouch if lean is None else lean
    out = [line(legs, legw), f'<path transform="translate(0 {r(y)})" d="M-22 -44 L42 -44 L30 -6 L-8 -6 Z" fill="{INK}"/>']
    b = [printed("M50 -88 L138 -112 L118 -94 L132 -80 L56 -56 Z", WING, sw),
         line("M0 -134 C-6 -156 0 -172 12 -184 M10 -135 C12 -154 24 -168 42 -172 M20 -132 C30 -146 46 -152 62 -148", crest_w),
         f'<circle cx="13" cy="-186" r="6.5" fill="{INK}"/><circle cx="45" cy="-172" r="6.5" fill="{INK}"/><circle cx="65" cy="-147" r="6.5" fill="{INK}"/>',
         printed("M-50 -92 C-52 -124 -22 -142 4 -138 C40 -133 62 -104 62 -72 C62 -38 38 -16 4 -16 C-30 -16 -48 -44 -50 -92 Z", PEN, sw),
         printed("M-4 -84 C16 -96 44 -86 48 -58 C28 -40 2 -48 -4 -84 Z", WING, sw),
         f'<path d="M-42 -108 L-60 -108 C-76 -105 -88 -92 -104 -80 C-88 -76 -76 -70 -60 -70 L-42 -72 Z" fill="{INK}"/>',
         line("M-98 -81 L-72 -87", 2.5, SHEET), f'<circle cx="-69" cy="-88" r="4" fill="{SHEET}"/>', line("M-52 -106 L-52 -73", 3, SHEET),
         f'<circle cx="-20" cy="-104" r="13" fill="{SHEET}" stroke="{INK}" stroke-width="{max(3, sw - 1)}"/>',
         f'<circle cx="-23.6" cy="-102.4" r="6.2" fill="{INK}"/>', line("M-37 -127 L-10 -122", 5)]
    out.append(f'<g transform="translate(0 {r(y)}) rotate({r(lean)} 0 -60)">{"".join(b)}</g>')
    # Where the nib tip lands, so the ink can end exactly there.
    a = math.radians(lean); px, py = -104, -80 - (-60)
    tip = (px * math.cos(a) - py * math.sin(a), y + -60 + px * math.sin(a) + py * math.cos(a))
    return "".join(out), tip

def svg(view, inner, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{inner}</svg>\n')

def icon(rounded=True):
    """Square mark: a ruled sheet; the bird bends down and strikes a grey line of filler in red."""
    s = 0.6
    bird, (tx, ty) = writing_bird(sw=7, legw=8, crest_w=9)
    base = 198                      # the rule the bird stands and writes on
    bx = 184                        # bird's feet
    nib = (bx + tx * s, base + ty * s)
    rules = "".join(f'<path d="M0 {yy} H256" stroke="{RULE}" stroke-width="3"/>' for yy in (38, 78, 118, 158, 198, 238))
    margin = f'<path d="M36 0 V256" stroke="{PEN}" stroke-opacity="0.4" stroke-width="3"/>'
    words = (f'<path d="M54 {base - 92} H198" stroke="{PENCIL}" stroke-width="13" stroke-linecap="round"/>'
             f'<path d="M54 {base - 52} H168" stroke="{PENCIL}" stroke-width="13" stroke-linecap="round"/>'
             f'<path d="M54 {base - 17} H{r(nib[0] - 10)}" stroke="{PENCIL}" stroke-width="13" stroke-linecap="round"/>')
    strike = f'<path d="M46 {base - 17} C80 {base - 19} {r(nib[0] - 40)} {base - 19} {r(nib[0] - 16)} {base - 13} S{r(nib[0] - 3)} {r(nib[1] - 4)} {r(nib[0])} {r(nib[1] - 2)}" fill="none" stroke="{PEN}" stroke-width="8" stroke-linecap="round"/>'
    rx = 56 if rounded else 0
    clip = f'<clipPath id="t"><rect width="256" height="256" rx="{rx}"/></clipPath>'
    body = (f'<g clip-path="url(#t)"><rect width="256" height="256" fill="{SHEET}"/>{rules}{margin}{words}{strike}'
            f'<g transform="translate({bx} {base}) scale({s})">{bird}</g></g>')
    border = f'<rect x="3.5" y="3.5" width="249" height="249" rx="{max(rx - 3.5, 0)}" fill="none" stroke="{INK}" stroke-width="7"/>' if rounded else ""
    return svg("0 0 256 256", f"<defs>{clip}</defs>{body}{border}", "Plainspoke")

def bird_alone():
    """The writing bird on a transparent ground, nib tip at (0, 0) of the drawing's baseline."""
    bird, (tx, ty) = writing_bird()
    return svg("-120 -215 250 225", bird, "Plainspoke"), (tx, ty)

if __name__ == "__main__":
    # Run from the repo root: python3 scripts/brand-logo.py
    out = sys.argv[1] if len(sys.argv) > 1 else "docs/brand/logo"
    open(f"{out}/plainspoke-icon.svg", "w").write(icon(True))
    open(f"{out}/plainspoke-icon-square.svg", "w").write(icon(False))
    b, tip = bird_alone()
    open(f"{out}/plainspoke-bird.svg", "w").write(b)
    print("ok", tip)
