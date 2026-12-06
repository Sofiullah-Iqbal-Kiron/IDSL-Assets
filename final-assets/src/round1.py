"""Round-1 concepts for IDSL, refined (v2): A Core, B Flow, C Keystone.

Usage: python -I logo/src/round1.py <out_dir> <font.ttf> <version>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Type, circle_path, fillet_path, n, rot180, svg_doc  # noqa: E402
from concepts import fold  # noqa: E402

BLACK = "#111111"
TONE = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a", "band": BLACK}


def core(x0=20, size=216, t=50, g=16, r_out=14, r_c=8, dot=True):
    """A: two identical L-brackets (one rotated 180 deg) with open corners lock around a core."""
    c = size - 2 * t - 2 * g
    X = [x0, x0 + t, x0 + t + g, x0 + t + g + c, x0 + t + 2 * g + c, x0 + size]
    a = [(X[0], X[0]), (X[3], X[0]), (X[3], X[1]), (X[1], X[1]), (X[1], X[3]), (X[0], X[3])]
    radii = [r_out, 0, 0, 0, 0, 0]
    if dot:  # round core: breaks the two-overlapping-squares (copy icon) silhouette
        pc = circle_path(128, 128, c / 2 + 3)
    else:
        pc = fillet_path([(X[2], X[2]), (X[3], X[2]), (X[3], X[3]), (X[2], X[3])], r_c)
    return [("a", fillet_path(a, radii)), ("b", fillet_path(rot180(a), radii)), ("c", pc)]


def keystone(R2=102, R1=50, g=12, key=30, cx=128, top=26, base=232, lift=0, r_base=6):
    """C: arch of two J-pieces and a keystone; lift raises the keystone above the arch line."""
    cy = top + R2
    h = g / 2

    def pt(r, theta, sgn):
        ux, uy = math.cos(theta), -math.sin(theta)
        t = math.sqrt(r * r - h * h)
        return (cx + t * ux + h * uy * sgn, cy + t * uy - h * ux * sgn)

    tl, tr = math.radians(90 + key / 2), math.radians(90 - key / 2)
    lo, li = pt(R2, tl, 1), pt(R1, tl, 1)
    ro, ri = pt(R2, tr, -1), pt(R1, tr, -1)
    klo, kli = pt(R2 + lift, tl, -1), pt(R1, tl, -1)
    kro, kri = pt(R2 + lift, tr, 1), pt(R1, tr, 1)
    xo_l, xi_l, xo_r, xi_r = cx - R2, cx - R1, cx + R2, cx + R1
    rb = r_base
    left = (f"M{n(lo[0])} {n(lo[1])}A{R2} {R2} 0 0 0 {n(xo_l)} {n(cy)}L{n(xo_l)} {n(base - rb)}"
            f"A{rb} {rb} 0 0 0 {n(xo_l + rb)} {n(base)}L{n(xi_l)} {n(base)}"
            f"L{n(xi_l)} {n(cy)}A{R1} {R1} 0 0 1 {n(li[0])} {n(li[1])}Z")
    right = (f"M{n(ro[0])} {n(ro[1])}A{R2} {R2} 0 0 1 {n(xo_r)} {n(cy)}L{n(xo_r)} {n(base - rb)}"
             f"A{rb} {rb} 0 0 1 {n(xo_r - rb)} {n(base)}L{n(xi_r)} {n(base)}"
             f"L{n(xi_r)} {n(cy)}A{R1} {R1} 0 0 0 {n(ri[0])} {n(ri[1])}Z")
    Rk = R2 + lift
    k = (f"M{n(klo[0])} {n(klo[1])}A{n(Rk)} {n(Rk)} 0 0 1 {n(kro[0])} {n(kro[1])}"
         f"L{n(kri[0])} {n(kri[1])}A{R1} {R1} 0 0 0 {n(kli[0])} {n(kli[1])}Z")
    return [("a", left), ("b", right), ("c", k)]


def body(parts, tonal, indent="  "):
    return "\n".join(f'{indent}<path id="{r}" fill="{TONE[r] if tonal else BLACK}" d="{d}"/>' for r, d in parts)


def lockup(parts, typ, tonal=False, cap=44.0, gap=46.0, x_right=236):
    size = cap / (typ.cap / typ.upem)
    lead = cap * 1.8
    top = 128 - (cap + lead) / 2
    x = x_right + gap
    d1, w1 = typ.path("Isaac Digital", size, x, top + cap, tracking=-0.012)
    d2, w2 = typ.path("Solution Lab", size, x, top + cap + lead, tracking=-0.012)
    w = x + max(w1, w2) + 24
    g = (f'  <g id="symbol">\n{body(parts, tonal, "    ")}\n  </g>\n'
         f'  <g id="wordmark" fill="{BLACK}">\n    <path d="{d1}"/>\n    <path d="{d2}"/>\n  </g>')
    return svg_doc(g, w=w, h=256, title="Isaac Digital Solution Lab logo")


VARIANTS = {
    "a-core": lambda: core(),
    "b-flow": lambda: fold(R=104, s=15),
    "c-keystone": lambda: keystone(lift=10, top=30),
}

if __name__ == "__main__":
    out, font, v = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    typ = Type(font, 700)
    for name, fn in VARIANTS.items():
        parts = fn()
        files = {
            "": svg_doc(body(parts, False), title=f"IDSL concept {name}"),
            "-grey": svg_doc(body(parts, True), title=f"IDSL concept {name}"),
            "-lockup": lockup(parts, typ),
            "-lockup-grey": lockup(parts, typ, tonal=True),
        }
        for suffix, doc in files.items():
            with open(os.path.join(out, f"{name}-{v}{suffix}.svg"), "w") as f:
                f.write(doc)
    print("written", len(VARIANTS) * 4, "files")
