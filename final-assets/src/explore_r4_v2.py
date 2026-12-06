"""Explore Round-4 v2: bolder Diamond-S ('Solution') geometries + trademark-distinct outer hooks."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import fillet_path, n, svg_doc  # noqa: E402

BLACK = "#111111"
TONES = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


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


def diamond_s_slotted(cx=128, cy=128, half_s=26, slit=10, depth=34, r_out=8, rot_deg=45):
    """Bold square-diamond S with wide 10-unit slits for crisp 16-32 px legibility."""
    h = half_s
    t = (2 * h - 2 * slit) / 3
    y1a = -h + t
    y1b = y1a + slit
    y2a = -h + 2 * t + slit
    y2b = y2a + slit
    x1 = h - depth
    x2 = -h + depth
    pts = [
        (-h, -h), (h, -h),
        (h, y1a), (x1, y1a), (x1, y1b), (h, y1b),
        (h, h), (-h, h),
        (-h, y2b), (x2, y2b), (x2, y2a), (-h, y2a),
    ]
    r_slit = slit / 2 - 0.1
    radii = [r_out, r_out, 2.5, r_slit, r_slit, 2.5, r_out, r_out, 2.5, r_slit, r_slit, 2.5]
    rpts = [rot_pt(cx + x, cy + y, rot_deg, cx, cy) for x, y in pts]
    return fillet_path(rpts, radii)


def diamond_s_true_upright(cx=128, cy=128, rx=34, ry=36, slit=9.5):
    """True pointed diamond (0 deg) carved by two horizontal S-slits so S reads upright inside a real diamond."""
    # Diamond vertices: top (0,-ry), right (rx,0), bottom (0,ry), left (-rx,0).
    # Edge x(y) at y: |x|/rx + |y|/ry = 1 -> x = rx * (1 - |y|/ry).
    def x_edge(y):
        return rx * (1.0 - abs(y) / ry)

    # Slit 1 from right at y in [-11, -1.5]; Slit 2 from left at y in [1.5, 11]
    # Wait: symmetric around y=0! Let slit center be at y = +/- 7 -> slit 1: [-11.5, -2.5]?
    # Wait: if middle bar is between y1b and y2a, let's place slit 1 at [-13, -3.5] and slit 2 at [+3.5, +13]!
    # Then top cap is [-36, -13] (h=23), middle bar is [-3.5, +3.5] (h=7? too thin! Make middle bar thicker, say [-5, +5]!).
    # Wait: ry=36 -> total height 72. Three bars + two slits = 72.
    # For diamond geometry, top cap is pointed (needs taller height ~19 to feel full), middle bar is wide (needs ~11 height):
    # Let's try: y1a = -15, y1b = -5.5 (slit=9.5), y2a = +5.5, y2b = +15!
    # Check: top cap [-36..-15] (21 tall, width at -15 is 2*rx*(1-15/36) = 39.7 wide!),
    # middle bar [-5.5..+5.5] (11 tall!), bottom cap [+15..+36] (21 tall!).
    y1a, y1b = -15.0, -5.5
    y2a, y2b = 5.5, 15.0
    # Depth: how far does slit 1 go past center? Say x1 = -11 (so left spine width from -x_edge(-10) to -11 is ~13.5!),
    # and slit 2 ends at x2 = +11!
    x1, x2 = -10.5, 10.5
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
    wpts = [(cx + x, cy + y) for x, y in pts]
    return fillet_path(wpts, radii)


def diamond_s_octagon_upright(cx=128, cy=128, h=27, slit=9.5, ch=12):
    """Chamfered diamond-octagon housing a bold upright geometric S (10-unit bar & 9.5-unit slits)."""
    bar = (2 * h - 2 * slit) / 3  # (54-19)/3 = 11.67
    y1a, y1b = -h + bar, -h + bar + slit
    y2a, y2b = -h + 2 * bar + slit, -h + 2 * bar + 2 * slit
    d = 34
    x1, x2 = h - d, -h + d
    pts = [
        (-h + ch, -h), (h - ch, -h), (h, -h + ch),
        (h, y1a), (x1, y1a), (x1, y1b), (h, y1b),
        (h, h - ch), (h - ch, h), (-h + ch, h), (-h, h - ch),
        (-h, y2b), (x2, y2b), (x2, y2a), (-h, y2a),
        (-h, -h + ch),
    ]
    r_sl = slit / 2 - 0.1
    radii = [5, 5, 5, 2.5, r_sl, r_sl, 2.5, 5, 5, 5, 5, 2.5, r_sl, r_sl, 2.5, 5]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


def cand1_handshake_diamond_s_45():
    """Bold 45-deg U-hooks + bold 45-deg Diamond-S (10-unit slits)."""
    a = u_arch_path(74, 100, leg_out=78, leg_in=0, rm=57, w=29, rot_deg=-45)
    b = u_arch_path(74, 100, leg_out=78, leg_in=0, rm=57, w=29, rot_deg=135)
    c = diamond_s_slotted(128, 128, half_s=26, slit=9.5, depth=33, r_out=8, rot_deg=45)
    return [("a", a), ("b", b), ("c", c)]


def cand2_bevel_diamond_s_45():
    """Bevel-tip Clasped U-hooks + bold 45-deg Diamond-S."""
    a = u_arch_path(74, 100, leg_out=70, leg_in=6, rm=57, w=30, rot_deg=-45, cap_out="flat", cap_in="round", r_tip=7)
    b = u_arch_path(74, 100, leg_out=70, leg_in=6, rm=57, w=30, rot_deg=135, cap_out="flat", cap_in="round", r_tip=7)
    c = diamond_s_slotted(128, 128, half_s=26, slit=9.5, depth=33, r_out=8, rot_deg=45)
    return [("a", a), ("b", b), ("c", c)]


def cand3_bevel_true_diamond_s():
    """Bevel-tip Clasped U-hooks + true pointed Diamond-S (upright S inside real diamond)."""
    a = u_arch_path(74, 100, leg_out=70, leg_in=6, rm=57, w=30, rot_deg=-45, cap_out="flat", cap_in="round", r_tip=7)
    b = u_arch_path(74, 100, leg_out=70, leg_in=6, rm=57, w=30, rot_deg=135, cap_out="flat", cap_in="round", r_tip=7)
    c = diamond_s_true_upright(128, 128, rx=34, ry=35, slit=9.5)
    return [("a", a), ("b", b), ("c", c)]


def cand4_handshake_octagon_s():
    """Rounded U-hooks + bold upright chamfer-diamond S."""
    a = u_arch_path(74, 100, leg_out=78, leg_in=0, rm=57, w=29, rot_deg=-45)
    b = u_arch_path(74, 100, leg_out=78, leg_in=0, rm=57, w=29, rot_deg=135)
    c = diamond_s_octagon_upright(128, 128, h=27, slit=9.5, ch=12)
    return [("a", a), ("b", b), ("c", c)]


def cand5_swirl_diamond_s():
    """Orbital Swirl J-hooks + bold 45-deg Diamond-S (highest trademark distinctiveness)."""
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

    c = diamond_s_slotted(128, 128, half_s=25, slit=9, depth=32, r_out=8, rot_deg=45)
    return [("a", j_hook(0)), ("b", j_hook(180)), ("c", c)]


def cand6_swirl_true_diamond_s():
    """Orbital Swirl J-hooks + upright true Diamond-S."""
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

    c = diamond_s_true_upright(128, 128, rx=33, ry=34, slit=9.5)
    return [("a", j_hook(0)), ("b", j_hook(180)), ("c", c)]


CANDS = {
    "01-u-diamond-s45": cand1_handshake_diamond_s_45,
    "02-bevel-diamond-s45": cand2_bevel_diamond_s_45,
    "03-bevel-true-diamond": cand3_bevel_true_diamond_s,
    "04-u-octagon-s": cand4_handshake_octagon_s,
    "05-swirl-diamond-s45": cand5_swirl_diamond_s,
    "06-swirl-true-diamond": cand6_swirl_true_diamond_s,
}

if __name__ == "__main__":
    import io
    import cairosvg
    from PIL import Image, ImageDraw

    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    thumbs = []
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

        im_g = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_g.encode(), output_width=200, output_height=200))).convert("RGBA")
        im_64 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_b.encode(), output_width=64, output_height=64))).convert("RGBA")
        im_24 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_b.encode(), output_width=24, output_height=24))).convert("RGBA")
        im_16 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_b.encode(), output_width=16, output_height=16))).convert("RGBA")
        thumbs.append((name, im_g, im_64, im_24, im_16))

    cols = 3
    rows = (len(thumbs) + cols - 1) // cols
    W, H, P = 250, 350, 20
    sheet = Image.new("RGB", (cols * W + P, rows * H + P), "#F4F4F1")
    d = ImageDraw.Draw(sheet)
    for i, (name, im_g, im_64, im_24, im_16) in enumerate(thumbs):
        r, c = divmod(i, cols)
        x = P + c * W
        y = P + r * H
        sheet.paste(im_g, (x + 15, y + 10), im_g)
        sheet.paste(im_64, (x + 25, y + 230), im_64)
        sheet.paste(im_24, (x + 110, y + 250), im_24)
        sheet.paste(im_16, (x + 155, y + 254), im_16)
        d.text((x + 15, y + 315), name, fill="#222222")
    sheet_path = os.path.join(out, "explore-r4-v2.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
