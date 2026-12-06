"""Round-6 concepts for IDSL: 6 distinct wrapper variants around the chosen Slanted Spark-S core.

Usage: .venv/bin/python -I logo/src/round6.py <out_dir> <font.ttf> <version>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Type, n, svg_doc  # noqa: E402
from round5 import s_slanted_spark, u_arch_path  # noqa: E402

BLACK = "#111111"
TONE = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


def polar(cx, cy, r, deg):
    rad = math.radians(deg)
    return (cx + r * math.cos(rad), cy + r * math.sin(rad))


def rot_pt(x, y, deg, cx=128, cy=128):
    r = math.radians(deg)
    dx, dy = x - cx, y - cy
    return (cx + dx * math.cos(r) - dy * math.sin(r), cy + dx * math.sin(r) + dy * math.cos(r))


def arc_band_fillet(cx, cy, r_out, r_in, deg_start, deg_end, r_tip=7):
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


def a_tight_bevel():
    """A: Tightened Bevel Clasp — compact 1:1 U-hooks with beveled outer tips."""
    a = u_arch_path(82, 102, leg_out=56, leg_in=8, rm=53, w=30, rot_deg=-45, cap_out="flat", cap_in="round", r_tip=7)
    b = u_arch_path(82, 102, leg_out=56, leg_in=8, rm=53, w=30, rot_deg=135, cap_out="flat", cap_in="round", r_tip=7)
    return [("a", a), ("b", b), ("c", s_slanted_spark(r=33))], 234


def b_orbital_swirl():
    """B: Orbital Swirl — sweeping 180-deg J-hooks (strongest DPDT separation from link-45deg)."""
    cx, cy = 128, 128
    r_o, r_i = 108, 78
    w = r_o - r_i
    r_piv = 60
    r_tm = (r_o + r_i) / 2 - r_piv
    r_to, r_ti = r_tm + w / 2, r_tm - w / 2
    start_deg = 175
    th = 292
    th2 = th + 112

    def j_hook(off):
        sd = start_deg + off
        t1 = th + off
        t2 = th2 + off
        c2 = polar(cx, cy, r_piv, t1)
        p_so, p_si = polar(cx, cy, r_o, sd), polar(cx, cy, r_i, sd)
        p_jo, p_ji = polar(cx, cy, r_o, t1), polar(cx, cy, r_i, t1)
        p_eo, p_ei = polar(c2[0], c2[1], r_to, t2), polar(c2[0], c2[1], r_ti, t2)
        return (
            f"M{n(p_so[0])} {n(p_so[1])}"
            f"A{n(r_o)} {n(r_o)} 0 0 1 {n(p_jo[0])} {n(p_jo[1])}"
            f"A{n(r_to)} {n(r_to)} 0 0 1 {n(p_eo[0])} {n(p_eo[1])}"
            f"A{n(w / 2)} {n(w / 2)} 0 0 1 {n(p_ei[0])} {n(p_ei[1])}"
            f"A{n(r_ti)} {n(r_ti)} 0 0 0 {n(p_ji[0])} {n(p_ji[1])}"
            f"A{n(r_i)} {n(r_i)} 0 0 0 {n(p_si[0])} {n(p_si[1])}"
            f"A{n(w / 2)} {n(w / 2)} 0 0 1 {n(p_so[0])} {n(p_so[1])}Z"
        )

    return [("a", j_hook(0)), ("b", j_hook(180)), ("c", s_slanted_spark(r=33))], 236


def c_comet_orbit():
    """C: Comet Orbit — circular outer arcs extending into 15-deg tangent wings aligned to S-cuts."""
    cx, cy = 128, 128
    r_o, r_i = 98, 68
    w = r_o - r_i
    r_tip = 7
    a_start = 150
    a_tan = 255  # 255 + 90 = 345 (-15 deg exact!)
    arm = 52

    def comet(off):
        sd = a_start + off
        td = a_tan + off
        dir_rad = math.radians(td + 90)
        ux, uy = math.cos(dir_rad), math.sin(dir_rad)
        do_o = math.degrees(r_tip / r_o)
        do_i = math.degrees(r_tip / r_i)
        p_so_r = polar(cx, cy, r_o - r_tip, sd)
        p_so_a = polar(cx, cy, r_o, sd + do_o)
        p_si_a = polar(cx, cy, r_i, sd + do_i)
        p_si_r = polar(cx, cy, r_i + r_tip, sd)

        p_to = polar(cx, cy, r_o, td)
        p_ti = polar(cx, cy, r_i, td)
        p_eo = (p_to[0] + arm * ux, p_to[1] + arm * uy)
        p_ei = (p_ti[0] + arm * ux, p_ti[1] + arm * uy)
        return (
            f"M{n(p_so_a[0])} {n(p_so_a[1])}"
            f"A{n(r_o)} {n(r_o)} 0 0 1 {n(p_to[0])} {n(p_to[1])}"
            f"L{n(p_eo[0])} {n(p_eo[1])}"
            f"A{n(w / 2)} {n(w / 2)} 0 0 1 {n(p_ei[0])} {n(p_ei[1])}"
            f"L{n(p_ti[0])} {n(p_ti[1])}"
            f"A{n(r_i)} {n(r_i)} 0 0 0 {n(p_si_a[0])} {n(p_si_a[1])}"
            f"A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p_si_r[0])} {n(p_si_r[1])}"
            f"L{n(p_so_r[0])} {n(p_so_r[1])}"
            f"A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p_so_a[0])} {n(p_so_a[1])}Z"
        )

    return [("a", comet(0)), ("b", comet(180)), ("c", s_slanted_spark(r=33))], 226


def d_asym_embrace():
    """D: Asymmetric Embrace — bold outer C-embrace + stepped counter-arc (old-references lineage)."""
    a = arc_band_fillet(129, 128, 102, 70, 56, 290, r_tip=7)
    b = arc_band_fillet(143, 128, 86, 56, 306, 40, r_tip=7)
    return [("a", a), ("b", b), ("c", s_slanted_spark(135, 128, r=32))], 229


def e_diagonal_comet():
    """E: Diagonal Wing Clasp — comet hooks rotated to 45-deg axis with beveled tips."""
    cx, cy = 128, 128
    r_o, r_i = 98, 68
    w = r_o - r_i
    r_tip = 7
    a_start = 120
    a_tan = 225  # 225 + 90 = 315 (-45 deg exact!)
    arm = 52

    def wing(off):
        sd = a_start + off
        td = a_tan + off
        dir_rad = math.radians(td + 90)
        ux, uy = math.cos(dir_rad), math.sin(dir_rad)
        nx, ny = (polar(cx, cy, r_i, td)[0] - polar(cx, cy, r_o, td)[0]) / w, (polar(cx, cy, r_i, td)[1] - polar(cx, cy, r_o, td)[1]) / w
        p_so = polar(cx, cy, r_o, sd)
        p_si = polar(cx, cy, r_i, sd)
        p_to = polar(cx, cy, r_o, td)
        p_ti = polar(cx, cy, r_i, td)
        p_eo = (p_to[0] + arm * ux, p_to[1] + arm * uy)
        p_ei = (p_ti[0] + arm * ux, p_ti[1] + arm * uy)
        p_eo_a = (p_eo[0] - r_tip * ux, p_eo[1] - r_tip * uy)
        p_eo_b = (p_eo[0] + r_tip * nx, p_eo[1] + r_tip * ny)
        p_ei_a = (p_ei[0] - r_tip * nx, p_ei[1] - r_tip * ny)
        p_ei_b = (p_ei[0] - r_tip * ux, p_ei[1] - r_tip * uy)
        return (
            f"M{n(p_so[0])} {n(p_so[1])}"
            f"A{n(r_o)} {n(r_o)} 0 0 1 {n(p_to[0])} {n(p_to[1])}"
            f"L{n(p_eo_a[0])} {n(p_eo_a[1])}"
            f"A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p_eo_b[0])} {n(p_eo_b[1])}"
            f"L{n(p_ei_a[0])} {n(p_ei_a[1])}"
            f"A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p_ei_b[0])} {n(p_ei_b[1])}"
            f"L{n(p_ti[0])} {n(p_ti[1])}"
            f"A{n(r_i)} {n(r_i)} 0 0 0 {n(p_si[0])} {n(p_si[1])}"
            f"A{n(w / 2)} {n(w / 2)} 0 0 1 {n(p_so[0])} {n(p_so[1])}Z"
        )

    return [("a", wing(0)), ("b", wing(180)), ("c", s_slanted_spark(r=33))], 226


def f_woven_orbit():
    """F: Woven Orbit — two eccentric orbital rings woven over/under around Slanted Spark-S."""
    alpha = -24
    d = 20
    c1x = 128 - d * math.cos(math.radians(alpha))
    c1y = 128 - d * math.sin(math.radians(alpha))
    c2x = 128 + d * math.cos(math.radians(alpha))
    c2y = 128 + d * math.sin(math.radians(alpha))
    r_o, r_i = 96, 66
    r_m = (r_o + r_i) / 2
    phi = math.degrees(math.acos(d / r_m))
    gap = 31
    a = arc_band_fillet(c1x, c1y, r_o, r_i, alpha + phi + gap, alpha + 360 + phi - gap, r_tip=7)
    b = arc_band_fillet(c2x, c2y, r_o, r_i, alpha + (180 + phi) + gap, alpha + 360 + (180 + phi) - gap, r_tip=7)
    return [("a", a), ("b", b), ("c", s_slanted_spark(r=30))], 242


def body(parts, tonal, indent="  "):
    return "\n".join(f'{indent}<path id="{r}" fill="{TONE[r] if tonal else BLACK}" d="{d}"/>' for r, d in parts)


def lockup(parts, x_right, typ_hero, typ_sub, tonal=False, cap_hero=80.0, cap_sub=26.0, gap_x=42.0, gap_y=22.0):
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
    "a-tight-bevel": a_tight_bevel,
    "b-orbital-swirl": b_orbital_swirl,
    "c-comet-orbit": c_comet_orbit,
    "d-asym-embrace": d_asym_embrace,
    "e-diagonal-wing": e_diagonal_comet,
    "f-woven-orbit": f_woven_orbit,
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
