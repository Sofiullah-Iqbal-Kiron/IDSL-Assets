"""Round-2 abstract concepts for IDSL based on old-references DNA and BD market research:
A Orbit Cycle, B Woven Cycle, C Handshake Loop.

Usage: .venv/bin/python -I logo/src/round2.py <out_dir> <font.ttf> <version>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Type, circle_path, n, svg_doc  # noqa: E402

BLACK = "#111111"
TONE = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


def polar(cx, cy, r, deg):
    rad = math.radians(deg)
    return (cx + r * math.cos(rad), cy + r * math.sin(rad))


def arc_band_fillet(cx, cy, r_out, r_in, deg_start, deg_end, r_tip=7):
    """Circular arc band from deg_start to deg_end (CW) with clean radial ends and corner fillets."""
    sweep = (deg_end - deg_start) % 360
    if sweep == 0:
        sweep = 360
    t = r_out - r_in
    r_tip = min(r_tip, t * 0.45)
    do_out = math.degrees(r_tip / r_out)
    do_in = math.degrees(r_tip / r_in) if r_in > 0 else 0

    p_so_r = polar(cx, cy, r_out - r_tip, deg_start)
    p_so_a = polar(cx, cy, r_out, deg_start + do_out)
    p_eo_a = polar(cx, cy, r_out, deg_end - do_out)
    p_eo_r = polar(cx, cy, r_out - r_tip, deg_end)

    p_ei_r = polar(cx, cy, r_in + r_tip, deg_end)
    p_ei_a = polar(cx, cy, r_in, deg_end - do_in)
    p_si_a = polar(cx, cy, r_in, deg_start + do_in)
    p_si_r = polar(cx, cy, r_in + r_tip, deg_start)

    large_out = 1 if (sweep - 2 * do_out) > 180 else 0
    large_in = 1 if (sweep - 2 * do_in) > 180 else 0

    return (
        f"M{n(p_so_a[0])} {n(p_so_a[1])}"
        f"A{n(r_out)} {n(r_out)} 0 {large_out} 1 {n(p_eo_a[0])} {n(p_eo_a[1])}"
        f"A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p_eo_r[0])} {n(p_eo_r[1])}"
        f"L{n(p_ei_r[0])} {n(p_ei_r[1])}"
        f"A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p_ei_a[0])} {n(p_ei_a[1])}"
        f"A{n(r_in)} {n(r_in)} 0 {large_in} 0 {n(p_si_a[0])} {n(p_si_a[1])}"
        f"A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p_si_r[0])} {n(p_si_r[1])}"
        f"L{n(p_so_r[0])} {n(p_so_r[1])}"
        f"A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p_so_a[0])} {n(p_so_a[1])}Z"
    )


def rot_pt(x, y, deg, cx=128, cy=128):
    r = math.radians(deg)
    dx, dy = x - cx, y - cy
    return (cx + dx * math.cos(r) - dy * math.sin(r), cy + dx * math.sin(r) + dy * math.cos(r))


def u_arch_path(ux, uy, leg_out, leg_in, rm, w, rot_deg):
    """Build a right-handed U-arch opening right before rotation, then rotate around (128,128)."""
    ro, ri = rm + w / 2, rm - w / 2
    rc = w / 2
    pts = [
        (ux + leg_out, uy - ro),
        (ux + leg_out, uy - ri),
        (ux, uy - ri),
        (ux, uy + ri),
        (ux + leg_in, uy + ri),
        (ux + leg_in, uy + ro),
        (ux, uy + ro),
        (ux, uy - ro),
    ]
    rpts = [rot_pt(x, y, rot_deg) for x, y in pts]
    return (
        f"M{n(rpts[0][0])} {n(rpts[0][1])}"
        f"A{n(rc)} {n(rc)} 0 0 1 {n(rpts[1][0])} {n(rpts[1][1])}"
        f"L{n(rpts[2][0])} {n(rpts[2][1])}"
        f"A{n(ri)} {n(ri)} 0 1 0 {n(rpts[3][0])} {n(rpts[3][1])}"
        f"L{n(rpts[4][0])} {n(rpts[4][1])}"
        f"A{n(rc)} {n(rc)} 0 0 1 {n(rpts[5][0])} {n(rpts[5][1])}"
        f"L{n(rpts[6][0])} {n(rpts[6][1])}"
        f"A{n(ro)} {n(ro)} 0 1 1 {n(rpts[7][0])} {n(rpts[7][1])}Z"
    )


def orbit_cycle():
    """A: Outer C-embrace + emerging cycle ring + focal spark (direct abstract evolution of old-references)."""
    c1x, c1y = 120, 129
    c2x, c2y = 166, 87
    outer = arc_band_fillet(c1x, c1y, 94, 62, 34, 296, r_tip=7)
    inner = arc_band_fillet(c2x, c2y, 65, 35, 296, 154, r_tip=7)
    spark = circle_path(c2x, c2y, 20)
    return [("a", outer), ("b", inner), ("c", spark)], 231


def woven_cycle():
    """B: Two eccentric orbital rings woven over/under around an active central spark."""
    alpha = -24
    d = 21
    c1x = 128 - d * math.cos(math.radians(alpha))
    c1y = 128 - d * math.sin(math.radians(alpha))
    c2x = 128 + d * math.cos(math.radians(alpha))
    c2y = 128 + d * math.sin(math.radians(alpha))
    r_o, r_i = 86, 54
    r_m = (r_o + r_i) / 2
    phi = math.degrees(math.acos(d / r_m))
    gap = 30
    a = arc_band_fillet(c1x, c1y, r_o, r_i, alpha + phi + gap, alpha + 360 + phi - gap, r_tip=7)
    b = arc_band_fillet(c2x, c2y, r_o, r_i, alpha + (180 + phi) + gap, alpha + 360 + (180 + phi) - gap, r_tip=7)
    c = circle_path(128, 128, 17)
    return [("a", a), ("b", b), ("c", c)], 233


def handshake_loop():
    """C: Two 180-deg modular U-loops hooking diagonally around an active core spark."""
    a = u_arch_path(84, 106, leg_out=72, leg_in=8, rm=50, w=28, rot_deg=-45)
    b = u_arch_path(84, 106, leg_out=72, leg_in=8, rm=50, w=28, rot_deg=135)
    c = circle_path(128, 128, 20)
    return [("a", a), ("b", b), ("c", c)], 232


def body(parts, tonal, indent="  "):
    return "\n".join(f'{indent}<path id="{r}" fill="{TONE[r] if tonal else BLACK}" d="{d}"/>' for r, d in parts)


def lockup(parts, x_right, typ_hero, typ_sub, tonal=False, cap_hero=80.0, cap_sub=26.0, gap_x=44.0, gap_y=22.0):
    sz_hero = cap_hero / (typ_hero.cap / typ_hero.upem)
    sz_sub = cap_sub / (typ_sub.cap / typ_sub.upem)
    total_h = cap_hero + gap_y + cap_sub
    top = 128 - total_h / 2
    y_hero = top + cap_hero
    y_sub = y_hero + gap_y + cap_sub
    x = x_right + gap_x
    d1, w1 = typ_hero.path("IDSL", sz_hero, x, y_hero, tracking=-0.02)
    d2, w2 = typ_sub.path("Isaac Digital Solution Lab", sz_sub, x + 2, y_sub, tracking=0.01)
    w = int(math.ceil(x + max(w1, w2) + 28))
    g = (
        f'  <g id="symbol">\n{body(parts, tonal, "    ")}\n  </g>\n'
        f'  <g id="wordmark" fill="{BLACK}">\n    <path d="{d1}"/>\n    <path d="{d2}"/>\n  </g>'
    )
    return svg_doc(g, w=w, h=256, title="Isaac Digital Solution Lab (IDSL) logo")


VARIANTS = {
    "a-orbit": orbit_cycle,
    "b-weave": woven_cycle,
    "c-relay": handshake_loop,
}

if __name__ == "__main__":
    out, font, v = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    typ_hero = Type(font, 800)
    typ_sub = Type(font, 600)
    for name, fn in VARIANTS.items():
        parts, x_right = fn()
        files = {
            "": svg_doc(body(parts, False), title=f"IDSL concept {name}"),
            "-grey": svg_doc(body(parts, True), title=f"IDSL concept {name}"),
            "-lockup": lockup(parts, x_right, typ_hero, typ_sub, tonal=False),
            "-lockup-grey": lockup(parts, x_right, typ_hero, typ_sub, tonal=True),
        }
        for suffix, doc in files.items():
            with open(os.path.join(out, f"{name}-{v}{suffix}.svg"), "w") as f:
                f.write(doc)
    print("written", len(VARIANTS) * 4, "files")
