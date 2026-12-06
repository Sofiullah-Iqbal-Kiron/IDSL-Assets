"""Explore Round-4: Handshake U-loops / Swirl hooks + Diamond-S ('Solution') center variations."""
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


def diamond_s_slotted(cx=128, cy=128, half_s=23, slit=7, depth=24, r_out=7, rot_deg=45):
    """Square of half-side `half_s` with two opposite S-slits, rotated `rot_deg` (45=diamond)."""
    # Build in unrotated square coords [-h, +h]^2:
    # S winds: top-right arm -> top-left -> middle bar -> bottom-right -> bottom-left arm.
    # Thickness of each horizontal bar = t = (2*half_s - 2*slit) / 3.
    h = half_s
    t = (2 * h - 2 * slit) / 3
    y1a = -h + t
    y1b = y1a + slit
    y2a = -h + 2 * t + slit
    y2b = y2a + slit
    # Slit 1 enters from right (+h) to (+h - depth) at [y1a, y1b]
    # Slit 2 enters from left (-h) to (-h + depth) at [y2a, y2b]
    # Outer corners filleted by r_out, inner slit tips rounded by slit/2 (or clean small fillet)!
    # Let's build polygon and fillet outer corners + rounded inner slit caps via fillet_path!
    x1 = h - depth
    x2 = -h + depth
    pts = [
        (-h, -h),
        (h, -h),
        (h, y1a),
        (x1, y1a),
        (x1, y1b),
        (h, y1b),
        (h, h),
        (-h, h),
        (-h, y2b),
        (x2, y2b),
        (x2, y2a),
        (-h, y2a),
    ]
    r_slit = slit / 2 - 0.1
    radii = [r_out, r_out, 2, r_slit, r_slit, 2, r_out, r_out, 2, r_slit, r_slit, 2]
    rpts = [rot_pt(cx + x, cy + y, rot_deg, cx, cy) for x, y in pts]
    return fillet_path(rpts, radii)


def diamond_s_upright(cx=128, cy=128, rx=26, ry=32, t=12, slit=8):
    """Diamond/octagonal outer silhouette (0 deg) housing an upright geometric S."""
    # Start with upright octagon/diamond bounding box, carved by 2 horizontal S slits
    # Actually let's draw a crisp upright geometric S whose outer contour tapers like a diamond!
    # A clean diamond (-rx,0)->(0,-ry)->(rx,0)->(0,ry) doesn't leave flat top/bottom for an upright S unless faceted.
    # Let's build an upright faceted S (hex/diamond outer bevels) with uniform stroke thickness!
    # Outer envelope: top (0, -32), upper-right (26, -12), right (26, 0)? Better: a rotated-hex / bevel-diamond S:
    pts = [
        (-16, -24), (0, -32), (22, -16), (22, -6), (10, -6), (10, -13), (0, -20), (-11, -12),
        (-11, -5), (22, 6), (22, 16), (0, 32), (-22, 16), (-22, 6), (-10, 6), (-10, 13),
        (0, 20), (11, 12), (11, 5), (-22, -6), (-22, -16)
    ]
    # Simpler & cleaner: upright rounded square/octagonal S!
    h = 23
    sl = 7.5
    bar = (2 * h - 2 * sl) / 3
    y1a, y1b = -h + bar, -h + bar + sl
    y2a, y2b = -h + 2 * bar + sl, -h + 2 * bar + 2 * sl
    # Octagonal diamond chamfer `ch = 11` on all 4 outer corners gives a strong diamond-like silhouette + upright S!
    ch = 10
    d = 28
    x1, x2 = h - d, -h + d
    pts = [
        (-h + ch, -h), (h - ch, -h), (h, -h + ch),
        (h, y1a), (x1, y1a), (x1, y1b), (h, y1b),
        (h, h - ch), (h - ch, h), (-h + ch, h), (-h, h - ch),
        (-h, y2b), (x2, y2b), (x2, y2a), (-h, y2a),
        (-h, -h + ch),
    ]
    r_sl = sl / 2 - 0.1
    radii = [4, 4, 4, 2, r_sl, r_sl, 2, 4, 4, 4, 4, 2, r_sl, r_sl, 2, 4]
    wpts = [(cx + x, cy + y) for x, y in pts]
    return fillet_path(wpts, radii)


def diamond_s_stepped(cx=128, cy=128, w=20, gap=9, rot_deg=45):
    """Bold S built from a clean single-ribbon zig-zag inside a rounded diamond footprint (no tiny inner slits!)."""
    # Think of a bold 2-part or 1-part stepped S: two opposing L-halves forming a diamond with a bold diagonal/stepped S channel!
    # Wait: even cleaner — a single continuous bold S tilted 45 deg (like a rotated S-square):
    # Top-left bar -> right -> down-right -> left -> down-left -> right!
    # Wait: let's test `diamond_s_slotted` with BIGGER `slit=9` and `half_s=26` so the S cuts are super bold!
    return diamond_s_slotted(cx, cy, half_s=25, slit=8.5, depth=32, r_out=8, rot_deg=rot_deg)


def cand1_diamond_s_45():
    """U-loops (wider cradle) + 45-deg slotted Diamond-S (reads S diagonally)."""
    a = u_arch_path(78, 102, leg_out=76, leg_in=2, rm=54, w=28, rot_deg=-45)
    b = u_arch_path(78, 102, leg_out=76, leg_in=2, rm=54, w=28, rot_deg=135)
    c = diamond_s_slotted(128, 128, half_s=24, slit=8.5, depth=31, r_out=7, rot_deg=45)
    return [("a", a), ("b", b), ("c", c)]


def cand2_diamond_s_upright_tilt():
    """U-loops + slotted Diamond-S rotated -15 deg (looks more like an upright 'S' while keeping diamond corners)."""
    a = u_arch_path(78, 102, leg_out=76, leg_in=2, rm=54, w=28, rot_deg=-45)
    b = u_arch_path(78, 102, leg_out=76, leg_in=2, rm=54, w=28, rot_deg=135)
    c = diamond_s_slotted(128, 128, half_s=24, slit=8.5, depth=31, r_out=7, rot_deg=-35)
    return [("a", a), ("b", b), ("c", c)]


def cand3_diamond_s_chamfer_upright():
    """U-loops + upright octagonal-diamond S (reads S upright at first glance!)."""
    a = u_arch_path(78, 102, leg_out=76, leg_in=2, rm=54, w=28, rot_deg=-45)
    b = u_arch_path(78, 102, leg_out=76, leg_in=2, rm=54, w=28, rot_deg=135)
    c = diamond_s_upright(128, 128)
    return [("a", a), ("b", b), ("c", c)]


def cand4_bevel_clasp_diamond_s():
    """Clasped Clutch (beveled outer tips, deeper wrap) + 45-deg Diamond-S core."""
    a = u_arch_path(78, 102, leg_out=68, leg_in=8, rm=54, w=29, rot_deg=-45, cap_out="flat", cap_in="round", r_tip=7)
    b = u_arch_path(78, 102, leg_out=68, leg_in=8, rm=54, w=29, rot_deg=135, cap_out="flat", cap_in="round", r_tip=7)
    c = diamond_s_slotted(128, 128, half_s=24, slit=8.5, depth=31, r_out=7, rot_deg=45)
    return [("a", a), ("b", b), ("c", c)]


def cand5_curved_s_core():
    """U-loops cradling a bold smooth S-curve spark inside a diamond negative-space pocket!"""
    # Instead of slits in a square, draw a thick rounded S-ribbon centered at (128,128) at -45 deg (or 0 deg)!
    # Let's draw a bold smooth S from two tangent circular arcs (thickness t=13, mid-radius rm=11 -> ro=17.5, ri=4.5 -> height = 2*(17.5+11)? wait: height=2*17.5+2*11=57!)
    cx, cy = 128, 128
    rm, w = 11.5, 13
    ro, ri = rm + w / 2, rm - w / 2  # 18, 5
    cy1, cy2 = cy - rm, cy + rm
    rc = w / 2
    p0_o, p0_i = polar(cx, cy1, ro, -15), polar(cx, cy1, ri, -15)
    p1_o, p1_i = polar(cx, cy2, ro, 165), polar(cx, cy2, ri, 165)
    s_rib = (
        f"M{n(p0_o[0])} {n(p0_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy1 + ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p1_i[0])} {n(p1_i[1])}"
        f"A{n(rc)} {n(rc)} 0 0 0 {n(p1_o[0])} {n(p1_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy2 - ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p0_i[0])} {n(p0_i[1])}"
        f"A{n(rc)} {n(rc)} 0 0 0 {n(p0_o[0])} {n(p0_o[1])}Z"
    )
    a = u_arch_path(78, 102, leg_out=76, leg_in=2, rm=54, w=28, rot_deg=-45)
    b = u_arch_path(78, 102, leg_out=76, leg_in=2, rm=54, w=28, rot_deg=135)
    return [("a", a), ("b", b), ("c", s_rib)]


def cand6_swirl_diamond_s():
    """C x A Orbital Swirl J-hooks cradling the Diamond-S ('Solution') core."""
    cx, cy = 128, 128
    r_o, r_i = 106, 76
    w = r_o - r_i
    r_piv = 58
    r_tm = (r_o + r_i) / 2 - r_piv
    r_to, r_ti = r_tm + w / 2, r_tm - w / 2
    start_deg = 175
    th = 292
    th2 = th + 115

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

    c = diamond_s_slotted(128, 128, half_s=23, slit=8, depth=29, r_out=7, rot_deg=45)
    return [("a", j_hook(0)), ("b", j_hook(180)), ("c", c)]


CANDS = {
    "01-diamond-s-45": cand1_diamond_s_45,
    "02-diamond-s-tilt": cand2_diamond_s_upright_tilt,
    "03-diamond-s-upright": cand3_diamond_s_chamfer_upright,
    "04-bevel-clasp-s": cand4_bevel_clasp_diamond_s,
    "05-smooth-s-core": cand5_curved_s_core,
    "06-swirl-diamond-s": cand6_swirl_diamond_s,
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
    sheet_path = os.path.join(out, "explore-r4.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
