"""Explore Round-5: 6 distinct central 'S' ('Solution') designs inside the Bevel Clasp U-hook frame."""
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


def u_arch_path(ux, uy, leg_out, leg_in, rm, w, rot_deg, cap_out="flat", cap_in="round", r_tip=7):
    ro, ri = rm + w / 2, rm - w / 2
    rc = w / 2
    pts = [
        (ux + leg_out, uy - ro), (ux + leg_out, uy - ri),
        (ux, uy - ri), (ux, uy + ri),
        (ux + leg_in, uy + ri), (ux + leg_in, uy + ro),
        (ux, uy + ro), (ux, uy - ro),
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


def clasp_frame():
    a = u_arch_path(78, 102, leg_out=66, leg_in=6, rm=54, w=29, rot_deg=-45, cap_out="flat", cap_in="round", r_tip=7)
    b = u_arch_path(78, 102, leg_out=66, leg_in=6, rm=54, w=29, rot_deg=135, cap_out="flat", cap_in="round", r_tip=7)
    return a, b


# S-1: Faceted Origami Ribbon S (true geometric S whose outer contour sits inside a diamond envelope, wide open counters!)
def s1_faceted_ribbon(cx=128, cy=128):
    # Built as a continuous thick 14-unit faceted S-path with 45-deg bevels & wide open mouth gaps!
    # Trace outer perimeter clockwise from top apex (0, -34):
    pts = [
        (0, -34),     # top apex
        (28, -6),     # upper-right shoulder
        (18, 4),      # upper-right tip inner corner? No, trace clean S!
    ]
    # Let's define an exact 13-unit-thick continuous folded S on a clean 45-deg grid:
    # Centerline: (18, -16) -> (0, -28) -> (-18, -10) -> (18, 10) -> (0, 28) -> (-18, 16)
    # Easier: exact polygon vertices on integer grid!
    pts = [
        (0, -34),     # 0: top point
        (28, -12),    # 1: upper-right wing tip
        (18, -2),     # 2: upper-right wing bottom
        (0, -16),     # 3: top inner chevron
        (-10, -8),    # 4: upper-left inner corner
        (24, 8),      # 5: lower-right outer hip
        (24, 18),     # 6: lower-right corner
        (0, 34),      # 7: bottom point
        (-28, 12),    # 8: lower-left wing tip
        (-18, 2),     # 9: lower-left wing top
        (0, 16),      # 10: bottom inner chevron
        (10, 8),      # 11: lower-right inner corner
        (-24, -8),    # 12: upper-left outer hip
        (-24, -18),   # 13: upper-left corner
    ]
    radii = [6, 5, 4, 4, 3, 5, 5, 6, 5, 4, 4, 3, 5, 5]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


# S-2: Bold Curved Ribbon S with 45-deg angled terminals (chunky, warm, super legible!)
def s2_chunky_curved_s(cx=128, cy=128):
    # Two bold semicircular loops joined smoothly in the center!
    # Let's make upper bowl center (cx, cy - 13), rm=13, w=15 -> ro=20.5, ri=5.5 (height = 2*(13+20.5)? wait: 2*13 + 2*20.5 = 67 -> 67 tall!)
    # Wait: let's check ro=20.5, cy1 = cy-13 -> top y = 128 - 33.5 = 94.5, bottom y = 128 + 33.5 = 161.5!
    # At junction (128,128): cy1 + ri = 128 - 13 + 5.5 = 120.5; cy2 - ro = 128 + 13 - 20.5 = 120.5! EXACT TANGENT!
    # Let's sweep upper bowl from -25 deg CCW around top/left to +90 deg, and lower bowl from 270 deg CW around right/bottom to 155 deg!
    rm, w = 13.0, 15.0
    ro, ri = rm + w / 2, rm - w / 2  # 20.5, 5.5
    cy1, cy2 = cy - rm, cy + rm
    rc = w / 2
    p0_o, p0_i = polar(cx, cy1, ro, -10), polar(cx, cy1, ri, -10)
    p1_o, p1_i = polar(cx, cy2, ro, 170), polar(cx, cy2, ri, 170)
    return (
        f"M{n(p0_o[0])} {n(p0_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy1 + ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p1_i[0])} {n(p1_i[1])}"
        f"A{n(rc)} {n(rc)} 0 0 0 {n(p1_o[0])} {n(p1_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy2 - ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p0_i[0])} {n(p0_i[1])}"
        f"A{n(rc)} {n(rc)} 0 0 0 {n(p0_o[0])} {n(p0_o[1])}Z"
    )


# S-3: Kinetic Slanted-Cut Diamond S (diamond with 15-deg forward-tilted S-slits for momentum!)
def s3_slanted_diamond_s(cx=128, cy=128, rx=34, ry=35):
    # Same true diamond envelope, but the two S-slits slope at -15 deg (climbing left->right) so the S looks dynamic!
    # Edge right/left: x = rx*(1 - |y|/ry)
    # Slit 1: upper edge y = -16 - 0.25*x, lower edge y = -6.5 - 0.25*x
    # Solve intersection of y = y0 + m*x with x/rx + y/ry = 1 (in upper-right quadrant x>0, y<0 -> x/rx - y/ry = 1):
    # x/rx - (y0 + m*x)/ry = 1 -> x*(1/rx - m/ry) = 1 + y0/ry -> x = (1 + y0/ry) / (1/rx - m/ry)
    m = -0.25

    def hit_ur(y0):
        x = (1.0 + y0 / ry) / (1.0 / rx - m / ry)
        return (x, y0 + m * x)

    y1a, y1b = -13.0, -3.5
    p1a_edge = hit_ur(y1a)
    p1b_edge = hit_ur(y1b)
    # End of slit 1 inside left side:
    x1_in = -11.5
    p1a_in = (x1_in, y1a + m * x1_in)
    p1b_in = (x1_in, y1b + m * x1_in)

    # Slit 2 is 180-deg rotated!
    p2a_edge = (-p1a_edge[0], -p1a_edge[1])
    p2b_edge = (-p1b_edge[0], -p1b_edge[1])
    p2a_in = (-p1a_in[0], -p1a_in[1])
    p2b_in = (-p1b_in[0], -p1b_in[1])

    pts = [
        (0, -ry),
        p1a_edge, p1a_in, p1b_in, p1b_edge,
        (rx, 0),
        (0, ry),
        p2a_edge, p2a_in, p2b_in, p2b_edge,
        (-rx, 0),
    ]
    r_sl = 4.6
    radii = [7, 2.5, r_sl, r_sl, 2.5, 7, 7, 2.5, r_sl, r_sl, 2.5, 7]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


# S-4: Split Twin-Wave S (two mirrored 180-deg curved hooks forming an S in negative/positive rhythm!)
def s4_split_twin_s(cx=128, cy=128):
    # Two bold opposing boomerang/comma halves separated by a central S-channel!
    # Wait: top half is a rounded triangle/hook pointing right; bottom half rotated 180!
    # Actually let's make two interlocking curved L-petals whose gap draws a clean S-wave,
    # OR two bold half-S chevrons forming a diamond with an S-gap down the middle!
    # Let's test: two crisp geometric halves of a diamond separated by an S-shaped negative space!
    # Outer diamond: (0,-34), (34,0), (0,34), (-34,0)
    # Top-left half (dark orange? or same orange!): curves around top & left, leaving an S channel through the center!
    # Wait: if the negative space is an S, then at small sizes it might read as a split diamond.
    # Better: make the POSITIVE shape a **2-part modular S** (top-hook + bottom-hook separated cleanly, or **interlocking S-spark**)!
    # Let's draw a bold **stepped geometric S** made of two mirrored curved J-hooks (top hook opens down-left, bottom hook opens up-right? No, that's just two halves!).
    # Wait: what about a **Modular 3-Segment S** (top wedge + diagonal core bar + bottom wedge, or two opposing rounded-C petals stacked like an S)?
    # Let's test **Stacked Rounded-C S** (upper C facing right? No, S has upper C facing right/down and lower C facing left/up, joined in the middle)!
    # What if the two halves meet at a crisp **45-deg stepped break** right in the center of the S?
    # Let's draw **Geometric Block-S** (clean rounded-corner `S` with diagonal `45°` spine — super strong silhouette!):
    pts = [
        (-6, -34),   # top-left bevel
        (16, -34),   # top-right
        (26, -24),   # upper-right drop
        (26, -15),   # upper-right lip
        (10, -15),
        (10, -21),
        (-10, -21),
        (-10, -8),
        (26, 8),     # diagonal/stepped waist to bottom-right!
        (26, 24),
        (16, 34),
        (-16, 34),
        (-26, 24),
        (-26, 15),
        (-10, 15),
        (-10, 21),
        (10, 21),
        (10, 8),
        (-26, -8),
        (-26, -24),
    ]
    # Let's adjust to sit cleanly inside a diamond envelope (top/bottom narrower, waist wider? Actually hexagon/octagon S):
    pts = [
        (0, -34), (24, -18), (24, -10), (9, -10), (9, -16), (0, -21), (-11, -14),
        (-11, -6), (25, 6), (25, 18), (0, 34), (-24, 18), (-24, 10), (-9, 10),
        (-9, 16), (0, 21), (11, 14), (11, 6), (-25, -6), (-25, -18),
    ]
    radii = [5, 5, 3, 3, 2, 3, 3, 2, 5, 5, 5, 5, 3, 3, 2, 3, 3, 2, 5, 5]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


# S-5: Infinity-Diamond S (Rounded Diamond outer frame with smooth S-wave cutouts inside!)
def s5_curved_cut_diamond(cx=128, cy=128, rx=34, ry=34):
    # Like Round 4's diamond_s_true_upright, EXCEPT the inner cutouts curve smoothly with big round ends (`r=5.5`, `slit=11`)
    # and slightly tapered spine so it feels much warmer and more fluid than flat rectangular slots!
    def x_edge(y):
        return rx * (1.0 - abs(y) / ry)

    y1a, y1b = -15.0, -4.0   # slit = 11!
    y2a, y2b = 4.0, 15.0
    x1, x2 = -11.0, 11.0
    pts = [
        (0, -ry),
        (x_edge(y1a), y1a), (x1, y1a), (x1, y1b), (x_edge(y1b), y1b),
        (rx, 0),
        (0, ry),
        (-x_edge(y2b), y2b), (x2, y2b), (x2, y2a), (-x_edge(y2a), y2a),
        (-rx, 0),
    ]
    radii = [8, 4, 5.4, 5.4, 4, 8, 8, 4, 5.4, 5.4, 4, 8]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


# S-6: Split-Gem S (Two interlocking offset diamond chevrons/halves separated by a bold S-channel)
def s6_split_gem_s(cx=128, cy=128):
    # Actually let's test a **45-deg Rotated Stepped S** that reads UNMISTAKABLY as S (no backward confusion!)
    # Wait: why did 01-diamond-s-45 in explore-r4 look good? If we keep the square-diamond at 45 deg,
    # and carve the S at 0 deg (or carve wide rounded notches at +/-45 deg)?
    # Even better: build a **bold Lightning/Bolt S** inside the diamond (sharp Z/S-like spark, super energetic)!
    # Top triangle pointing right-up -> central diagonal S-spine -> bottom triangle pointing left-down!
    pts = [
        (-4, -34),    # top apex slightly left
        (28, -12),    # top-right corner
        (6, -12),     # notch in
        (16, -2),     #Wait — trace clean 1-piece S-bolt:
    ]
    # Clean S-bolt / kinetic gem:
    # Start top apex (0,-34) -> right-top (28,-8) -> notch (2,-8)? No, that's a Z!
    # For an S-bolt: start top-right (26,-16) -> top apex (0,-34) -> left-mid (-26,-8) -> center-right (12, 4) -> bottom-right (26, 8)?
    # Trace carefully:
    # Top bar goes left->right; spine goes top-left->bottom-right; bottom bar goes right->left!
    # Outer points: top (0,-34), right (32, 0), bottom (0, 34), left (-32, 0).
    # Enter slit from upper-right edge toward center-left; enter slit from lower-left edge toward center-right!
    # Wait: that IS `diamond_s_true_upright`! What if the slits enter from TOP-LEFT and BOTTOM-RIGHT? No, that makes a Z!
    # What makes an S-bolt DISTINCT from `diamond_s_true_upright`?
    # A **curved / serpentine S-monogram** nested inside a diamond negative-space frame (like `s2_chunky_curved_s` with flat 45-deg diamond-parallel tips)!
    # Let's build `s6_diamond_tip_s`: a thick smooth S whose top-right and bottom-left tips taper cleanly to 45-deg diamond points!
    pts = [
        (0, -34), (24, -16), (12, -8), (0, -18), (-11, -10),
        (26, 6), (26, 16), (0, 34), (-24, 16), (-12, 8), (0, 18), (11, 10),
        (-26, -6), (-26, -16),
    ]
    radii = [6, 5, 4, 4, 3, 5, 5, 6, 5, 4, 4, 3, 5, 5]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


CANDS = {
    "s1-faceted-ribbon": s1_faceted_ribbon,
    "s2-chunky-curved": s2_chunky_curved_s,
    "s3-slanted-diamond": s3_slanted_diamond_s,
    "s4-block-hex-s": s4_split_twin_s,
    "s5-soft-diamond-s": s5_curved_cut_diamond,
    "s6-serpent-gem-s": s6_split_gem_s,
}

if __name__ == "__main__":
    import io
    import cairosvg
    from PIL import Image, ImageDraw

    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    a_path, b_path = clasp_frame()
    thumbs = []
    NAVY, CYAN, ORANGE = "#0E2148", "#18A4E0", "#FF7A1C"

    for name, fn in CANDS.items():
        c_path = fn()
        parts = [("a", a_path), ("b", b_path), ("c", c_path)]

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
    sheet_path = os.path.join(out, "explore-r5.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
