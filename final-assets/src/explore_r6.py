"""Explore Round-6: 6 wrapper variants around the chosen Slanted Spark-S core."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import fillet_path, n, svg_doc  # noqa: E402
from round5 import s_slanted_spark, u_arch_path  # noqa: E402

BLACK = "#111111"
TONES = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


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


def w1_tight_bevel_clasp():
    """Tighter, squarer Bevel Clasp (1:1 app-icon friendly) around Slanted Spark-S."""
    a = u_arch_path(82, 102, leg_out=56, leg_in=8, rm=53, w=30, rot_deg=-45, cap_out="flat", cap_in="round", r_tip=7)
    b = u_arch_path(82, 102, leg_out=56, leg_in=8, rm=53, w=30, rot_deg=135, cap_out="flat", cap_in="round", r_tip=7)
    return [("a", a), ("b", b), ("c", s_slanted_spark(r=33))]


def w2_swirl_hooks():
    """Curved 180-deg J-hooks (highest DPDT trademark distance from link-45deg)."""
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

    return [("a", j_hook(0)), ("b", j_hook(180)), ("c", s_slanted_spark(r=33))]


def w3_comet_hooks():
    """Two 180-deg aerodynamic D-hooks: curved circular outer arc + straight tangent modular arm."""
    # Starts as circular arc R=96..66 (t=30) from 165 -> 290 deg, then extends straight tangentially along 20 deg?
    # Wait: at angle theta=285 deg (top), tangent goes RIGHT (+15 deg)!
    # Let's compute exact tangent arm from angle th=255 deg (going along 345 deg = -15 deg, parallel to the S-cuts!!)!
    # Wait: at th=260 deg (top-left of top), tangent direction is th + 90 = 350 deg (-10 deg)!
    # If we start arc at 120 deg (bottom-left) -> sweep CW to 255 deg (top), tangent goes at 255+90 = 345 deg (-15 deg)!
    # Let's check! At 255 deg on R=96..66: outer is (128 + 96*cos(255), 128 + 96*sin(255)) = (103, 35);
    # inner is (128 + 66*cos(255), 128 + 66*sin(255)) = (111, 64).
    # Extend straight by length L=62 along -15 deg (dir = cos(-15), sin(-15) = (0.966, -0.259)):
    # tip outer = (103 + 60, 35 - 16) = (163, 19) -> wait, y=19 is close to top! Adjust R=90..60 (t=30), L=56!
    # Also check: rotate 180 deg for Hook B -> Hook B sweeps 300 -> 75 deg and extends straight along 165 deg!
    cx, cy = 128, 128
    r_o, r_i = 92, 62
    w = r_o - r_i
    r_tip = 7
    a_start = 115
    a_tan = 255  # tangent dir = 255 + 90 = 345 (-15 deg, echoes the S-cuts!)
    arm = 54

    def comet(off):
        sd = a_start + off
        td = a_tan + off
        dir_rad = math.radians(td + 90)
        ux, uy = math.cos(dir_rad), math.sin(dir_rad)
        # Start bevel at sd
        do_o = math.degrees(r_tip / r_o)
        do_i = math.degrees(r_tip / r_i)
        p_so_r = polar(cx, cy, r_o - r_tip, sd)
        p_so_a = polar(cx, cy, r_o, sd + do_o)
        p_si_a = polar(cx, cy, r_i, sd + do_i)
        p_si_r = polar(cx, cy, r_i + r_tip, sd)

        p_to = polar(cx, cy, r_o, td)
        p_ti = polar(cx, cy, r_i, td)
        # Straight arm tip with round cap OR bevel cap (let's use round cap at leading tip, bevel at tail!)
        # Actually, bevel at straight tip + round at curved tail (or round at straight tip) -> test round tip first!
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

    return [("a", comet(0)), ("b", comet(180)), ("c", s_slanted_spark(r=33))]


def w4_asymmetric_orbit_c():
    """Asymmetric A x C hybrid wrapper: bold outer C-embrace on left + dynamic inner-stepped counter-arc on right."""
    # Left C-embrace: R=106..74 (t=32), 68 -> 278 deg (210 deg)
    a = arc_band_fillet(128, 128, 106, 74, 68, 278, r_tip=7)
    # Right emerging counter-arc: shifted right/slightly tighter? Or concentric at R=90..60 from 298 -> 50?
    # Let's shift right arc center to (134, 128), R=84..54, sweeping 290 -> 75 deg (145 deg)!
    # Wait: check top gap between `a` (tip at 278 deg, R=106..74 -> x=142.8, y=23..55) and `b` (tip at 290 deg around 134,128, R=84..54 -> x=162.7, y=49..77):
    # Let's shift `a` left slightly (122, 128) R=102..70 (55 -> 285), and `b` right (138, 128) R=86..56 (295 -> 75)?
    # Better: keep concentric or clean stepped orbit!
    a = arc_band_fillet(124, 128, 104, 72, 60, 285, r_tip=7)
    b = arc_band_fillet(136, 128, 86, 56, 295, 78, r_tip=7)
    return [("a", a), ("b", b), ("c", s_slanted_spark(130, 128, r=32))]


def w5_diamond_shield_brackets():
    """Two rotated 180-deg faceted curved-square brackets (squircle C-arms) echoing the diamond S."""
    # Think of a rounded-square ring (rotated 45 deg like a rounded diamond!) split cleanly at two opposite sides!
    # Wait: if we split a 45-deg rounded diamond ring at top-right & bottom-left? Earlier we warned against `< >` chevrons!
    # What if we split a **0-deg upright rounded-square ring** (outer R=96, inner R=64, rx=34!) along the **-45° diagonal**?!
    # Picture that!! An upright rounded square (`[-96..96]^2` with generous `rx=36` corners -> squircle!) sliced diagonally at `-45°` (top-right and bottom-left gaps -> wait: split at `+45°` or `-45°` turns the two halves into upright `L`-cradles with big soft corners, NOT `< >` code brackets!)
    # Let's compute exact clean squircle-brackets:
    # Bracket A (bottom-left cradle): outer corner at (-92, +92) rounded `r=46`, extending up to (-92, -32) and right to (+32, +92)!
    # Thickness w = 30 -> inner corner at (-62, +62) rounded `r=16`!
    # Look: it's an upright L-cradle with huge `r=46` friendly curved back, embracing the diamond from bottom-left,
    # and Bracket B (top-right cradle) is rotated 180 deg!
    # Wait: check Round 1 `Core` (which was sharp L-brackets around a circle). With `r_out=54` (nearly circular corner!), does it look fresh & curved, or too close to Round 1? Let's render and LOOK!
    w = 29
    x0, x1 = 36, 220
    xm = 148
    pts_a = [
        (x0, x0 + 20), (x0 + w, x0 + 20),
        (x0 + w, x1 - w), (xm, x1 - w),
        (xm, x1), (x0, x1),
    ]
    a = fillet_path(pts_a, [8, 8, 22, 8, 8, 52])
    pts_b = [(256 - x, 256 - y) for x, y in pts_a]
    b = fillet_path(pts_b, [8, 8, 22, 8, 8, 52])
    return [("a", a), ("b", b), ("c", s_slanted_spark(r=33))]


def w6_interlocking_orbital_arcs():
    """Two eccentric broken rings (Woven Cycle style) cradling Slanted Spark-S inside the shared lens."""
    alpha = -24
    d = 20
    c1x = 128 - d * math.cos(math.radians(alpha))
    c1y = 128 - d * math.sin(math.radians(alpha))
    c2x = 128 + d * math.cos(math.radians(alpha))
    c2y = 128 + d * math.sin(math.radians(alpha))
    r_o, r_i = 92, 62  # inner clear radius = 62 - 20 = 42 -> fits r=31 Slanted Spark-S cleanly!
    r_m = (r_o + r_i) / 2
    phi = math.degrees(math.acos(d / r_m))
    gap = 28
    a = arc_band_fillet(c1x, c1y, r_o, r_i, alpha + phi + gap, alpha + 360 + phi - gap, r_tip=7)
    b = arc_band_fillet(c2x, c2y, r_o, r_i, alpha + (180 + phi) + gap, alpha + 360 + (180 + phi) - gap, r_tip=7)
    return [("a", a), ("b", b), ("c", s_slanted_spark(r=30))]


CANDS = {
    "w1-tight-bevel": w1_tight_bevel_clasp,
    "w2-swirl-hooks": w2_swirl_hooks,
    "w3-comet-hooks": w3_comet_hooks,
    "w4-asym-orbit": w4_asymmetric_orbit_c,
    "w5-squircle-cradle": w5_diamond_shield_brackets,
    "w6-woven-rings": w6_interlocking_orbital_arcs,
}

if __name__ == "__main__":
    import io
    import cairosvg
    from PIL import Image, ImageDraw

    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    thumbs = []
    NAVY, CYAN, ORANGE = "#0E2148", "#18A4E0", "#FF7A1C"

    for name, fn in CANDS.items():
        parts = fn()
        body_g = "\n".join(f'  <path id="{r}" fill="{TONES[r]}" d="{d}"/>' for r, d in parts)
        doc_g = svg_doc(body_g, title=name)
        with open(os.path.join(out, f"{name}-grey.svg"), "w") as f:
            f.write(doc_g)

        body_b = "\n".join(f'  <path id="{r}" fill="{BLACK}" d="{d}"/>' for r, d in parts)
        doc_b = svg_doc(body_b, title=name)
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(doc_b)

        fills = {"a": NAVY, "b": CYAN, "c": ORANGE}
        body_c = "\n".join(f'  <path id="{r}" fill="{fills[r]}" d="{d}"/>' for r, d in parts)
        doc_c = svg_doc(body_c, title=name)

        im_c = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_c.encode(), output_width=200, output_height=200))).convert("RGBA")
        im_64 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_b.encode(), output_width=64, output_height=64))).convert("RGBA")
        im_24 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_b.encode(), output_width=24, output_height=24))).convert("RGBA")
        im_16 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_b.encode(), output_width=16, output_height=16))).convert("RGBA")
        thumbs.append((name, im_c, im_64, im_24, im_16))

    cols = 3
    rows = (len(thumbs) + cols - 1) // cols
    W, H, P = 250, 350, 20
    sheet = Image.new("RGB", (cols * W + P, rows * H + P), "#F4F4F1")
    d = ImageDraw.Draw(sheet)
    for i, (name, im_c, im_64, im_24, im_16) in enumerate(thumbs):
        r, c = divmod(i, cols)
        x = P + c * W
        y = P + r * H
        sheet.paste(im_c, (x + 15, y + 10), im_c)
        sheet.paste(im_64, (x + 25, y + 230), im_64)
        sheet.paste(im_24, (x + 110, y + 250), im_24)
        sheet.paste(im_16, (x + 155, y + 254), im_16)
        d.text((x + 15, y + 315), name, fill="#222222")
    sheet_path = os.path.join(out, "explore-r6.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
