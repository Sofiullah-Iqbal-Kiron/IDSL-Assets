"""Round-4 concepts for IDSL: Handshake / Clasped / Swirl hooks cradling an upright Diamond-S ('Solution') core.

Usage: .venv/bin/python -I logo/src/round4.py <out_dir> <font.ttf> <version>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Type, fillet_path, n, svg_doc  # noqa: E402

BLACK = "#111111"
TONE = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


def polar(cx, cy, r, deg):
    rad = math.radians(deg)
    return (cx + r * math.cos(rad), cy + r * math.sin(rad))


def rot_pt(x, y, deg, cx=128, cy=128):
    r = math.radians(deg)
    dx, dy = x - cx, y - cy
    return (cx + dx * math.cos(r) - dy * math.sin(r), cy + dx * math.sin(r) + dy * math.cos(r))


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


def diamond_s_true_upright(cx=128, cy=128, rx=34, ry=34, slit=9.5):
    """True 45-deg diamond carved by two horizontal S-slits so S reads upright inside a real diamond."""
    def x_edge(y):
        return rx * (1.0 - abs(y) / ry)

    y1a, y1b = -14.0, -4.5
    y2a, y2b = 4.5, 14.0
    x1, x2 = -11.5, 11.5
    pts = [
        (0, -ry),
        (x_edge(y1a), y1a), (x1, y1a), (x1, y1b), (x_edge(y1b), y1b),
        (rx, 0),
        (0, ry),
        (-x_edge(y2b), y2b), (x2, y2b), (x2, y2a), (-x_edge(y2a), y2a),
        (-rx, 0),
    ]
    r_sl = slit / 2 - 0.1
    radii = [7, 2.5, r_sl, r_sl, 2.5, 7, 7, 2.5, r_sl, r_sl, 2.5, 7]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


def handshake_s():
    """A: Rounded U-hooks cradling the upright Diamond-S ('Solution') core."""
    a = u_arch_path(78, 102, leg_out=74, leg_in=0, rm=54, w=28, rot_deg=-45)
    b = u_arch_path(78, 102, leg_out=74, leg_in=0, rm=54, w=28, rot_deg=135)
    c = diamond_s_true_upright(128, 128, rx=34, ry=34, slit=9.5)
    return [("a", a), ("b", b), ("c", c)], 238


def clasp_s():
    """B: Bevel-tip Clasped U-hooks cradling the upright Diamond-S ('Solution') core."""
    a = u_arch_path(78, 102, leg_out=66, leg_in=6, rm=54, w=29, rot_deg=-45, cap_out="flat", cap_in="round", r_tip=7)
    b = u_arch_path(78, 102, leg_out=66, leg_in=6, rm=54, w=29, rot_deg=135, cap_out="flat", cap_in="round", r_tip=7)
    c = diamond_s_true_upright(128, 128, rx=34, ry=34, slit=9.5)
    return [("a", a), ("b", b), ("c", c)], 238


def swirl_s():
    """C: Sweeping orbital J-hooks cradling the upright Diamond-S ('Solution') core."""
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

    c = diamond_s_true_upright(128, 128, rx=34, ry=34, slit=9.5)
    return [("a", j_hook(0)), ("b", j_hook(180)), ("c", c)], 236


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
    "a-handshake-s": handshake_s,
    "b-clasp-s": clasp_s,
    "c-swirl-s": swirl_s,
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
