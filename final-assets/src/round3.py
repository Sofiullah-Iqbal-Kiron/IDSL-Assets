"""Round-3 concepts for IDSL: refined A-lineage & C-lineage + A x C hybrids.

Usage: .venv/bin/python -I logo/src/round3.py <out_dir> <font.ttf> <version>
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


def u_arch_path(ux, uy, leg_out, leg_in, rm, w, rot_deg, cap_out="round", cap_in="round", r_tip=7):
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

    if cap_out == "round":
        end_out = f"M{n(rpts[0][0])} {n(rpts[0][1])}A{n(rc)} {n(rc)} 0 0 1 {n(rpts[1][0])} {n(rpts[1][1])}"
    else:
        p0a = rot_pt(ux + leg_out - r_tip, uy - ro, rot_deg)
        p0b = rot_pt(ux + leg_out, uy - ro + r_tip, rot_deg)
        p1a = rot_pt(ux + leg_out, uy - ri - r_tip, rot_deg)
        p1b = rot_pt(ux + leg_out - r_tip, uy - ri, rot_deg)
        end_out = (
            f"M{n(p0a[0])} {n(p0a[1])}A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p0b[0])} {n(p0b[1])}"
            f"L{n(p1a[0])} {n(p1a[1])}A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p1b[0])} {n(p1b[1])}"
        )

    if cap_in == "round":
        end_in = f"L{n(rpts[4][0])} {n(rpts[4][1])}A{n(rc)} {n(rc)} 0 0 1 {n(rpts[5][0])} {n(rpts[5][1])}"
    else:
        p4a = rot_pt(ux + leg_in - r_tip, uy + ri, rot_deg)
        p4b = rot_pt(ux + leg_in, uy + ri + r_tip, rot_deg)
        p5a = rot_pt(ux + leg_in, uy + ro - r_tip, rot_deg)
        p5b = rot_pt(ux + leg_in - r_tip, uy + ro, rot_deg)
        end_in = (
            f"L{n(p4a[0])} {n(p4a[1])}A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p4b[0])} {n(p4b[1])}"
            f"L{n(p5a[0])} {n(p5a[1])}A{n(r_tip)} {n(r_tip)} 0 0 1 {n(p5b[0])} {n(p5b[1])}"
        )

    return (
        f"{end_out}"
        f"L{n(rpts[2][0])} {n(rpts[2][1])}"
        f"A{n(ri)} {n(ri)} 0 1 0 {n(rpts[3][0])} {n(rpts[3][1])}"
        f"{end_in}"
        f"L{n(rpts[6][0])} {n(rpts[6][1])}"
        f"A{n(ro)} {n(ro)} 0 1 1 {n(rpts[7][0])} {n(rpts[7][1])}Z"
    )


def pill_rot(cx, cy, half_len, r, deg):
    pts = [
        (cx - half_len, cy - r),
        (cx + half_len, cy - r),
        (cx + half_len, cy + r),
        (cx - half_len, cy + r),
    ]
    rp = [rot_pt(x, y, deg, cx, cy) for x, y in pts]
    return (
        f"M{n(rp[0][0])} {n(rp[0][1])}"
        f"L{n(rp[1][0])} {n(rp[1][1])}"
        f"A{n(r)} {n(r)} 0 0 1 {n(rp[2][0])} {n(rp[2][1])}"
        f"L{n(rp[3][0])} {n(rp[3][1])}"
        f"A{n(r)} {n(r)} 0 0 1 {n(rp[0][0])} {n(rp[0][1])}Z"
    )


def a1_orbit_cycle():
    """A: Refined Orbit Cycle — outer embrace + emerging cycle ring + bolder focal spark."""
    c1x, c1y = 120, 129
    c2x, c2y = 166, 87
    outer = arc_band_fillet(c1x, c1y, 95, 62, 34, 294, r_tip=7)
    inner = arc_band_fillet(c2x, c2y, 66, 35, 294, 156, r_tip=7)
    spark = circle_path(c2x, c2y, 21)
    return [("a", outer), ("b", inner), ("c", spark)], 232


def a2_orbit_cradle():
    """B: A x C Hybrid — outer C-embrace cradling a modular 45-deg U-hook around the active spark."""
    dx = 18
    outer = arc_band_fillet(118 + dx, 128, 98, 65, 34, 294, r_tip=7)
    ro, ri = 40 + 13, 40 - 13
    rc = 13
    ux, uy = 129 + dx, 128
    pts = [
        (ux + 35, uy - ro), (ux + 35, uy - ri), (ux, uy - ri), (ux, uy + ri),
        (ux + 35, uy + ri), (ux + 35, uy + ro), (ux, uy + ro), (ux, uy - ro),
    ]
    rpts = [rot_pt(x, y, -45, 128 + dx, 128) for x, y in pts]
    b = (
        f"M{n(rpts[0][0])} {n(rpts[0][1])}"
        f"A{n(rc)} {n(rc)} 0 0 1 {n(rpts[1][0])} {n(rpts[1][1])}"
        f"L{n(rpts[2][0])} {n(rpts[2][1])}"
        f"A{n(ri)} {n(ri)} 0 1 0 {n(rpts[3][0])} {n(rpts[3][1])}"
        f"L{n(rpts[4][0])} {n(rpts[4][1])}"
        f"A{n(rc)} {n(rc)} 0 0 1 {n(rpts[5][0])} {n(rpts[5][1])}"
        f"L{n(rpts[6][0])} {n(rpts[6][1])}"
        f"A{n(ro)} {n(ro)} 0 1 1 {n(rpts[7][0])} {n(rpts[7][1])}Z"
    )
    sp = rot_pt(175 + dx, 128, -45, 128 + dx, 128)
    spark = circle_path(sp[0], sp[1], 19)
    return [("a", outer), ("b", b), ("c", spark)], 237


def c1_orbital_swirl():
    """C: C x A Hybrid — two 180-deg curved J-hooks swirling around an active core spark."""
    cx, cy = 128, 128
    r_o, r_i = 104, 72
    w = r_o - r_i
    r_piv = 56
    r_tm = (r_o + r_i) / 2 - r_piv
    r_to, r_ti = r_tm + w / 2, r_tm - w / 2
    start_deg = 175
    th = 292
    th2 = th + 120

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

    c = circle_path(128, 128, 20)
    return [("a", j_hook(0)), ("b", j_hook(180)), ("c", c)], 232


def c2_handshake_bold():
    """D: Refined Handshake Loop — bolder 31-unit strokes and punchier 20-unit core for 16 px."""
    a = u_arch_path(84, 105, leg_out=72, leg_in=6, rm=49, w=31, rot_deg=-45)
    b = u_arch_path(84, 105, leg_out=72, leg_in=6, rm=49, w=31, rot_deg=135)
    c = circle_path(128, 128, 20)
    return [("a", a), ("b", b), ("c", c)], 238


def c3_clasped_clutch():
    """E: Clasped Clutch — deeper wrap around the core with architectural filleted outer terminals."""
    a = u_arch_path(82, 104, leg_out=66, leg_in=14, rm=52, w=32, rot_deg=-45, cap_out="flat", cap_in="round", r_tip=7)
    b = u_arch_path(82, 104, leg_out=66, leg_in=14, rm=52, w=32, rot_deg=135, cap_out="flat", cap_in="round", r_tip=7)
    c = circle_path(128, 128, 21)
    return [("a", a), ("b", b), ("c", c)], 238


def c4_kinetic_bridge():
    """F: Kinetic Bridge — two modular U-loops joined by an active 45-deg capsule spark."""
    a = u_arch_path(82, 104, leg_out=72, leg_in=4, rm=50, w=30, rot_deg=-45)
    b = u_arch_path(82, 104, leg_out=72, leg_in=4, rm=50, w=30, rot_deg=135)
    c = pill_rot(128, 128, half_len=14, r=18, deg=-45)
    return [("a", a), ("b", b), ("c", c)], 238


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
    "a-orbit-cycle": a1_orbit_cycle,
    "b-orbit-cradle": a2_orbit_cradle,
    "c-orbital-swirl": c1_orbital_swirl,
    "d-handshake-bold": c2_handshake_bold,
    "e-clasped-clutch": c3_clasped_clutch,
    "f-kinetic-bridge": c4_kinetic_bridge,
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
