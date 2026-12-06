"""Round-1 exploration, batch 2."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import fillet_path, n, rot180, svg_doc  # noqa: E402
from explore import write, pinwheel  # noqa: E402


def keystone(R2=104, R1=52, g=12, key=36, cx=128, top=24, base=232):
    cy = top + R2
    h = g / 2

    def pt(r, theta, sgn):
        ux, uy = math.cos(theta), -math.sin(theta)
        px, py = uy * sgn, -ux * sgn
        t = math.sqrt(r * r - h * h)
        return (cx + t * ux + h * px, cy + t * uy + h * py)

    tl, tr = math.radians(90 + key / 2), math.radians(90 - key / 2)
    lo, li = pt(R2, tl, 1), pt(R1, tl, 1)          # left piece crown edge
    ro, ri = pt(R2, tr, -1), pt(R1, tr, -1)        # right piece crown edge
    klo, kli = pt(R2, tl, -1), pt(R1, tl, -1)      # keystone left edge
    kro, kri = pt(R2, tr, 1), pt(R1, tr, 1)        # keystone right edge
    left = (f"M{n(lo[0])} {n(lo[1])}A{R2} {R2} 0 0 0 {n(cx - R2)} {n(cy)}L{n(cx - R2)} {base}"
            f"L{n(cx - R1)} {base}L{n(cx - R1)} {n(cy)}A{R1} {R1} 0 0 1 {n(li[0])} {n(li[1])}Z")
    right = (f"M{n(ro[0])} {n(ro[1])}A{R2} {R2} 0 0 1 {n(cx + R2)} {n(cy)}L{n(cx + R2)} {base}"
             f"L{n(cx + R1)} {base}L{n(cx + R1)} {n(cy)}A{R1} {R1} 0 0 0 {n(ri[0])} {n(ri[1])}Z")
    key_d = (f"M{n(klo[0])} {n(klo[1])}A{R2} {R2} 0 0 1 {n(kro[0])} {n(kro[1])}"
             f"L{n(kri[0])} {n(kri[1])}A{R1} {R1} 0 0 0 {n(kli[0])} {n(kli[1])}Z")
    return [("a", left), ("b", right), ("c", key_d)]


def steps(x0=24, size=208, k=3, g=12, r=14):
    """Square split by a staircase seam into two identical interlocking stepped pieces."""
    cell = size / (k + 1)
    h = g / 2
    # upper-left piece rows: widths (k+0.5 .. 0.5) cells; build outline clockwise
    pts = [(x0, x0)]
    pts.append((x0 + (k + 0.5) * cell - h, x0))
    for i in range(k + 1):
        w = (k + 0.5 - i) * cell - h
        y_bot = x0 + (i + 1) * cell - h
        pts.append((x0 + w, y_bot))
        if i < k:
            w_next = (k - 0.5 - i) * cell - h
            pts.append((x0 + w_next, y_bot))
    pts.append((x0, x0 + size))
    # remove the last step overshoot: final row width 0.5 cell reaches bottom edge
    radii = [r] + [0] * (len(pts) - 2) + [r]
    a = fillet_path(pts, radii)
    return [("a", a), ("b", fillet_path(rot180(pts), radii))]


def halves(R=84, g=14, d=40, cx=128, cy=128):
    """Two half-discs slid past each other along a shared vertical seam."""
    xl, xr = cx - g / 2, cx + g / 2
    yl, yr = cy - d / 2, cy + d / 2
    left = f"M{n(xl)} {n(yl - R)}A{R} {R} 0 0 0 {n(xl)} {n(yl + R)}Z"
    right = f"M{n(xr)} {n(yr - R)}A{R} {R} 0 0 1 {n(xr)} {n(yr + R)}Z"
    return [("a", left), ("b", right)]


def fold_square(x0=24, size=208, s=14, r=44, turn=None):
    """Rounded square cut by two slits from opposite sides (one band folded into three layers)."""
    t = (size - 2 * s) / 3
    turn = t if turn is None else turn
    x1 = x0 + size
    y1a, y1b = x0 + t, x0 + t + s
    y2a, y2b = x0 + 2 * t + s, x0 + 2 * t + 2 * s
    rc = s / 2
    e1 = x0 + turn            # slit 1 (opens right) ends here on the left
    e2 = x1 - turn            # slit 2 (opens left) ends here on the right
    d = (f"M{n(x0 + r)} {n(x0)}L{n(x1 - r)} {n(x0)}A{r} {r} 0 0 1 {n(x1)} {n(x0 + r)}"
         f"L{n(x1)} {n(y1a)}L{n(e1 + rc)} {n(y1a)}A{n(rc)} {n(rc)} 0 0 0 {n(e1 + rc)} {n(y1b)}"
         f"L{n(x1)} {n(y1b)}L{n(x1)} {n(x1 - r)}A{r} {r} 0 0 1 {n(x1 - r)} {n(x1)}"
         f"L{n(x0 + r)} {n(x1)}A{r} {r} 0 0 1 {n(x0)} {n(x1 - r)}"
         f"L{n(x0)} {n(y2b)}L{n(e2 - rc)} {n(y2b)}A{n(rc)} {n(rc)} 0 0 0 {n(e2 - rc)} {n(y2a)}"
         f"L{n(x0)} {n(y2a)}L{n(x0)} {n(x0 + r)}A{r} {r} 0 0 1 {n(x0 + r)} {n(x0)}Z")
    return [("a", d)]


if __name__ == "__main__":
    out = sys.argv[1]
    write(out, "b2-keystone-fixed", keystone())
    write(out, "d1-steps3", steps(k=3))
    write(out, "d2-steps2", steps(k=2))
    write(out, "e1-halves", halves())
    write(out, "f1-fold-square", fold_square())
    write(out, "a3c-pinwheel-heavy", pinwheel(t=52, g=16))
    write(out, "a3d-pinwheel-round", pinwheel(t=44, g=16, r_out=28, r_c=10))
    print("ok")
