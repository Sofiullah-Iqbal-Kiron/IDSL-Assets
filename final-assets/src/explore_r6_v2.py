"""Explore Round-6 v2: fix gaps on Comet Hooks, Asym Orbit, and Woven Rings around Slanted Spark-S."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import n, svg_doc  # noqa: E402
from round5 import s_slanted_spark  # noqa: E402
from explore_r6 import arc_band_fillet, polar, w1_tight_bevel_clasp, w2_swirl_hooks  # noqa: E402

BLACK = "#111111"
TONES = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


def w3_comet_hooks_fixed():
    """Two 180-deg aerodynamic comet-hooks with crisp 16-unit negative-space gaps."""
    cx, cy = 128, 128
    r_o, r_i = 98, 68
    w = r_o - r_i
    r_tip = 7
    a_start = 152   # starts on left-bottom, leaves ~30-deg gap to other hook's straight tip!
    a_tan = 258     # tangent dir = 258 + 90 = 348 (-12 deg, echoes S-slit angle!)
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

    return [("a", comet(0)), ("b", comet(180)), ("c", s_slanted_spark(r=33))]


def w3b_comet_hooks_bevel():
    """Same aerodynamic comet-hooks with beveled straight tips & round curved tail (flipped finish)."""
    cx, cy = 128, 128
    r_o, r_i = 98, 68
    w = r_o - r_i
    r_tip = 7
    a_start = 152
    a_tan = 258
    arm = 52

    def comet(off):
        sd = a_start + off
        td = a_tan + off
        dir_rad = math.radians(td + 90)
        ux, uy = math.cos(dir_rad), math.sin(dir_rad)
        # Normal inward from outer to inner at td:
        nx, ny = (polar(cx, cy, r_i, td)[0] - polar(cx, cy, r_o, td)[0]) / w, (polar(cx, cy, r_i, td)[1] - polar(cx, cy, r_o, td)[1]) / w
        p_so = polar(cx, cy, r_o, sd)
        p_si = polar(cx, cy, r_i, sd)
        p_to = polar(cx, cy, r_o, td)
        p_ti = polar(cx, cy, r_i, td)
        p_eo = (p_to[0] + arm * ux, p_to[1] + arm * uy)
        p_ei = (p_ti[0] + arm * ux, p_ti[1] + arm * uy)
        # Bevel at straight tip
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

    return [("a", comet(0)), ("b", comet(180)), ("c", s_slanted_spark(r=33))]


def w4_asym_orbit_fixed():
    """Asymmetric A x C hybrid wrapper: outer C-embrace on left + stepped inner arc on right (clean 16-unit gaps)."""
    a = arc_band_fillet(122, 128, 102, 70, 56, 290, r_tip=7)
    # Right inner arc centered at (136, 128), R=84..54 -> outer 84 vs a's tips (157..196):
    # At 305 -> 58 deg: check top tip of b (305 deg around 136,128 -> (184, 59)) vs a's top tip (290 deg around 122,128 -> (157, 32)) -> dist 38!
    # Check bottom tip of b (58 deg around 136,128 -> (180, 199)) vs a's bottom tip (56 deg around 122,128 -> (179, 212)) -> too close!
    # Stop b at 38 deg (bottom-right: (136+66, 128+51.7)=(202, 180)) vs a's 56 deg ((179, 212)) -> dist 40!
    b = arc_band_fillet(136, 128, 86, 56, 306, 40, r_tip=7)
    return [("a", a), ("b", b), ("c", s_slanted_spark(128, 128, r=32))]


def w6_woven_rings_v2():
    """Woven eccentric orbital rings with wider 32-deg gaps and bolder channel around Slanted Spark-S."""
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
    return [("a", a), ("b", b), ("c", s_slanted_spark(r=30))]


CANDS = {
    "w1-tight-bevel": w1_tight_bevel_clasp,
    "w2-swirl-hooks": w2_swirl_hooks,
    "w3-comet-round": w3_comet_hooks_fixed,
    "w3b-comet-bevel": w3b_comet_hooks_bevel,
    "w4-asym-orbit": w4_asym_orbit_fixed,
    "w6-woven-rings": w6_woven_rings_v2,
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
    sheet_path = os.path.join(out, "explore-r6-v2.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
