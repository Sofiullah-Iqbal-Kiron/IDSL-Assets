"""Round-1 exploration variants for IDSL (imports the builders from concepts.py)."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import fillet_path, n, rot180, svg_doc  # noqa: E402
from concepts import BLACK  # noqa: E402

GREY = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


def interlock_sharp(x0=20, size=216, g=18, r_out=20, r_c=0):
    u = (size - 2 * g) / 3
    X = [x0, x0 + u, x0 + u + g, x0 + 2 * u + g, x0 + 2 * u + 2 * g, x0 + size]
    a = [(X[0], X[0]), (X[5], X[0]), (X[5], X[1]), (X[1], X[1]), (X[1], X[3]), (X[0], X[3])]
    radii = [r_out, r_out, 0, 0, 0, 0]
    c = [(X[2], X[2]), (X[3], X[2]), (X[3], X[3]), (X[2], X[3])]
    return [("a", fillet_path(a, radii)), ("b", fillet_path(rot180(a), radii)), ("c", fillet_path(c, r_c))]


def pinwheel(x0=20, t=44, g=16, r_out=14, r_c=0):
    """Two L-brackets with open corners frame a centre block (rotational, open frame)."""
    c = 216 - 2 * t - 2 * g
    X = [x0, x0 + t, x0 + t + g, x0 + t + g + c, x0 + t + 2 * g + c, x0 + 216]
    a = [(X[0], X[0]), (X[3], X[0]), (X[3], X[1]), (X[1], X[1]), (X[1], X[3]), (X[0], X[3])]
    radii = [r_out, 0, 0, 0, 0, 0]
    cc = [(X[2], X[2]), (X[3], X[2]), (X[3], X[3]), (X[2], X[3])]
    return [("a", fillet_path(a, radii)), ("b", fillet_path(rot180(a), radii)), ("c", fillet_path(cc, r_c))]


def lapjoint(R=104, g=14, o=28, cx=128, cy=128):
    """A disc split by a stepped seam into two identical interlocking halves."""
    h = g / 2

    def ytop(x):
        return cy - math.sqrt(R * R - (x - cx) ** 2)

    def ybot(x):
        return cy + math.sqrt(R * R - (x - cx) ** 2)

    xa, xb = cx + o - h, cx - o - h      # left piece: upper edge x, lower edge x
    d = (f"M{n(xa)} {n(ytop(xa))}L{n(xa)} {n(cy - h)}L{n(xb)} {n(cy - h)}L{n(xb)} {n(ybot(xb))}"
         f"A{n(R)} {n(R)} 0 0 1 {n(xa)} {n(ytop(xa))}Z")
    # right piece = 180 deg rotation
    xa2, xb2 = 2 * cx - xa, 2 * cx - xb
    d2 = (f"M{n(xa2)} {n(2 * cy - ytop(xa))}L{n(xa2)} {n(cy + h)}L{n(xb2)} {n(cy + h)}"
          f"L{n(xb2)} {n(2 * cy - ybot(xb))}A{n(R)} {n(R)} 0 0 1 {n(xa2)} {n(2 * cy - ytop(xa))}Z")
    return [("a", d), ("b", d2)]


def keystone(R2=104, R1=52, g=12, key=34, cx=128, top=24, base=232):
    """An arch: two J-shaped halves (leg + quarter arch) and a keystone wedge at the crown."""
    cy = top + R2
    h = g / 2
    half = math.radians(key / 2)

    def seam_pts(r, side):
        # point on radius r along the seam line offset h from the crown wedge edge
        ang = math.pi / 2 + side * half          # angle from +x axis, measured upward
        ux, uy = math.cos(ang), -math.sin(ang)     # unit along the radial edge (screen coords)
        px, py = -uy * side, ux * side             # perpendicular, pointing away from crown
        # solve |c + t*u + h*p| = r  ->  t = sqrt(r^2 - h^2)
        t = math.sqrt(r * r - h * h)
        return (cx + t * ux + h * px, cy + t * uy + h * py)

    def piece(side):
        # side = +1 -> left piece (crown edge at 90+key/2), -1 -> right piece
        o_out = seam_pts(R2, side)
        o_in = seam_pts(R1, side)
        xo = cx - side * R2
        xi = cx - side * R1
        sw = 0 if side == 1 else 1
        return (f"M{n(o_out[0])} {n(o_out[1])}A{n(R2)} {n(R2)} 0 0 {sw} {n(xo)} {n(cy)}"
                f"L{n(xo)} {n(base)}L{n(xi)} {n(base)}L{n(xi)} {n(cy)}"
                f"A{n(R1)} {n(R1)} 0 0 {1 - sw} {n(o_in[0])} {n(o_in[1])}Z")

    # keystone between the two seams (offset inward by h on each side)
    def kpt(r, side):
        ang = math.pi / 2 + side * half
        ux, uy = math.cos(ang), -math.sin(ang)
        px, py = uy * side, -ux * side            # perpendicular toward the crown
        t = math.sqrt(r * r - h * h)
        return (cx + t * ux + h * px, cy + t * uy + h * py)

    lo, li, ro, ri = kpt(R2, 1), kpt(R1, 1), kpt(R2, -1), kpt(R1, -1)
    k = (f"M{n(lo[0])} {n(lo[1])}A{n(R2)} {n(R2)} 0 0 1 {n(ro[0])} {n(ro[1])}"
         f"L{n(ri[0])} {n(ri[1])}A{n(R1)} {n(R1)} 0 0 0 {n(li[0])} {n(li[1])}Z")
    return [("a", piece(1)), ("b", piece(-1)), ("c", k)]


def write(out, name, parts):
    for suffix, tonal in (("", False), ("-grey", True)):
        body = "\n".join(f'  <path id="{r}" fill="{GREY[r] if tonal else BLACK}" d="{d}"/>' for r, d in parts)
        with open(os.path.join(out, f"{name}{suffix}.svg"), "w") as f:
            f.write(svg_doc(body, title=f"IDSL exploration {name}"))


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    write(out, "a2-interlock-sharp", interlock_sharp())
    write(out, "a3-pinwheel", pinwheel())
    write(out, "a3b-pinwheel-thin", pinwheel(t=36, g=14))
    write(out, "c2-lapjoint", lapjoint())
    write(out, "c2b-lapjoint-deep", lapjoint(o=40))
    write(out, "b2-keystone", keystone())
    print("ok")
