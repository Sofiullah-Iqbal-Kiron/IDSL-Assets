"""Build IDSL round-1 logo concepts as SVG (black master, tonal grey, horizontal lockup).

Usage: python -I logo/src/concepts.py <out_dir> <font.ttf> [version]
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Type, circle_path, fillet_path, n, rot180, svg_doc  # noqa: E402

BLACK = "#111111"


# ---------------------------------------------------------------- A: Interlock
def interlock(x0=20, size=216, g=18, r_out=36, r_c=10, centre="square", r_tip=0):
    """Two identical L-pieces (one rotated 180 deg) lock around a centre block on a 3x3 grid."""
    u = (size - 2 * g) / 3
    X = [x0, x0 + u, x0 + u + g, x0 + 2 * u + g, x0 + 2 * u + 2 * g, x0 + size]
    a = [(X[0], X[0]), (X[5], X[0]), (X[5], X[1]), (X[1], X[1]), (X[1], X[3]), (X[0], X[3])]
    r_in = r_c + g  # concave corner concentric with the centre block -> even seam ring
    radii = [r_out, r_out, 0, r_in, r_tip, 0]
    pa = fillet_path(a, radii)
    pb = fillet_path(rot180(a), radii)
    if centre == "circle":
        pc = circle_path(128, 128, u / 2)
    else:
        c = [(X[2], X[2]), (X[3], X[2]), (X[3], X[3]), (X[2], X[3])]
        pc = fillet_path(c, r_c)
    return [("a", pa), ("b", pb), ("c", pc)]


# ---------------------------------------------------------------- B: Fold
def fold(R=104, s=14, turn=None, cx=128, cy=128):
    """A disc cut by two slits from opposite sides: one band folded into three layers (an S)."""
    t = (2 * R - 2 * s) / 3
    turn = t if turn is None else turn
    top = cy - R
    y1a, y1b = top + t, top + t + s          # slit 1 opens on the right
    y2a, y2b = top + 2 * t + s, top + 2 * t + 2 * s  # slit 2 opens on the left
    rc = s / 2

    def xr(y):
        return cx + math.sqrt(R * R - (y - cy) ** 2)

    def xl(y):
        return cx - math.sqrt(R * R - (y - cy) ** 2)

    x_end1 = xl((y1a + y1b) / 2) + turn          # left end of slit 1
    x_end2 = xr((y2a + y2b) / 2) - turn          # right end of slit 2
    d = (f"M{n(xr(y1a))} {n(y1a)}"
         f"L{n(x_end1 + rc)} {n(y1a)}A{n(rc)} {n(rc)} 0 0 0 {n(x_end1 + rc)} {n(y1b)}"
         f"L{n(xr(y1b))} {n(y1b)}"
         f"A{n(R)} {n(R)} 0 0 1 {n(xl(y2b))} {n(y2b)}"
         f"L{n(x_end2 - rc)} {n(y2b)}A{n(rc)} {n(rc)} 0 0 0 {n(x_end2 - rc)} {n(y2a)}"
         f"L{n(xl(y2a))} {n(y2a)}"
         f"A{n(R)} {n(R)} 0 0 1 {n(xr(y1a))} {n(y1a)}Z")
    return [("band", d)]


# ---------------------------------------------------------------- C: Overlap
def overlap(x0=24, side=128, R=80, g=12, rs=16):
    """A square and a circle centred on the square's corner; their shared quarter is its own piece."""
    k = x0 + side                     # square's far corner = circle centre
    h = g / 2
    rb = R + h                        # bite radius in the square
    sq = (f"M{n(x0 + rs)} {n(x0)}L{n(k - rs)} {n(x0)}A{n(rs)} {n(rs)} 0 0 1 {n(k)} {n(x0 + rs)}"
          f"L{n(k)} {n(k - rb)}A{n(rb)} {n(rb)} 0 0 0 {n(k - rb)} {n(k)}"
          f"L{n(x0 + rs)} {n(k)}A{n(rs)} {n(rs)} 0 0 1 {n(x0)} {n(k - rs)}"
          f"L{n(x0)} {n(x0 + rs)}A{n(rs)} {n(rs)} 0 0 1 {n(x0 + rs)} {n(x0)}Z")
    e = math.sqrt(R * R - h * h)
    ci = (f"M{n(k + h)} {n(k - e)}A{n(R)} {n(R)} 0 1 1 {n(k - e)} {n(k + h)}"
          f"L{n(k + h)} {n(k + h)}Z")
    rq = R - h
    eq = math.sqrt(rq * rq - h * h)
    q = (f"M{n(k - h)} {n(k - h)}L{n(k - h)} {n(k - eq)}"
         f"A{n(rq)} {n(rq)} 0 0 0 {n(k - eq)} {n(k - h)}Z")
    return [("square", sq), ("circle", ci), ("lens", q)]


TONES = {
    "a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a",
    "band": BLACK,
    "square": BLACK, "circle": "#4d4d4d", "lens": "#9a9a9a",
}


def body(parts, tonal=False, indent="  "):
    return "\n".join(f'{indent}<path id="{role}" fill="{TONES[role] if tonal else BLACK}" d="{d}"/>'
                     for role, d in parts)


def lockup(parts, typ, tonal=False, lines=("Isaac Digital", "Solution Lab"), cap=46.0, gap=50.0):
    size = cap / (typ.cap / typ.upem)
    lead = cap * 1.78
    top = 128 - (cap + lead) / 2
    y1, y2 = top + cap, top + cap + lead
    x = 236 + gap
    d1, w1 = typ.path(lines[0], size, x, y1, tracking=-0.01)
    d2, w2 = typ.path(lines[1], size, x, y2, tracking=-0.01)
    w = x + max(w1, w2) + 28
    g = (f'  <g id="symbol">\n{body(parts, tonal, "    ")}\n  </g>\n'
         f'  <g id="wordmark" fill="{BLACK}">\n    <path d="{d1}"/>\n    <path d="{d2}"/>\n  </g>')
    return svg_doc(g, w=w, h=256, title="Isaac Digital Solution Lab logo")


def main():
    out, font = sys.argv[1], sys.argv[2]
    v = sys.argv[3] if len(sys.argv) > 3 else "v1"
    os.makedirs(out, exist_ok=True)
    typ = Type(font, 700)
    concepts = {
        "a-interlock": interlock(),
        "a-interlock-dot": interlock(centre="circle"),
        "b-fold": fold(),
        "c-overlap": overlap(),
    }
    for name, parts in concepts.items():
        for suffix, doc in (
            ("", svg_doc(body(parts), title=f"IDSL concept {name}")),
            ("-grey", svg_doc(body(parts, tonal=True), title=f"IDSL concept {name}")),
            ("-lockup", lockup(parts, typ)),
        ):
            p = os.path.join(out, f"{name}-{v}{suffix}.svg")
            with open(p, "w") as f:
                f.write(doc)
            print(p)


if __name__ == "__main__":
    main()
