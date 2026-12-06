"""Explore Round-2 v5: test fixed Interlock-U, refined Woven Rings, and a bold Concept C orbital loop."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import circle_path, fillet_path, n, rot180, svg_doc  # noqa: E402

BLACK = "#111111"
TONES = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


def polar(cx, cy, r, deg):
    rad = math.radians(deg)
    return (cx + r * math.cos(rad), cy + r * math.sin(rad))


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


def rot_pt(x, y, deg, cx=128, cy=128):
    r = math.radians(deg)
    dx, dy = x - cx, y - cy
    return (cx + dx * math.cos(r) - dy * math.sin(r), cy + dx * math.sin(r) + dy * math.cos(r))


def u_arch_path(ux, uy, leg_out, leg_in, rm, w, rot_deg, r_tip=6):
    """Build a right-handed U-arch opening right (+x before rotation), then rotate around (128,128)."""
    ro, ri = rm + w / 2, rm - w / 2
    # Before rotation: center at (ux, uy), semicircle on left (x <= ux), legs extend +x
    # Top leg (y = uy - rm) length = leg_out; Bottom leg (y = uy + rm) length = leg_in
    pts = [
        (ux + leg_out, uy - ro),  # top-right outer
        (ux + leg_out, uy - ri),  # top-right inner
        (ux, uy - ri),            # top-arc inner
        (ux, uy + ri),            # bottom-arc inner
        (ux + leg_in, uy + ri),   # bottom-right inner
        (ux + leg_in, uy + ro),   # bottom-right outer
        (ux, uy + ro),            # bottom-arc outer
        (ux, uy - ro),            # top-arc outer
    ]
    rpts = [rot_pt(x, y, rot_deg) for x, y in pts]
    # Let's construct exact SVG path with arcs on the left semicircle (ux, uy)!
    # Outer arc from rpts[6] (bottom) to rpts[7] (top): in standard right-handed coords, bottom->left->top is CW (sweep=1)!
    # Inner arc from rpts[2] (top) to rpts[3] (bottom): top->left->bottom is CCW (sweep=0)!
    # Wait: let's add small corner fillets or round caps on leg tips (radius w/2 or r_tip)!
    # Let's use clean semicircular tip on inner leg, filleted or round cap on outer leg -> round cap rc = w/2!
    rc = w / 2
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


def b1_woven_rings_v2():
    """Woven interlocking rings with wider inner lens (r=18 spark) and balanced cuts."""
    alpha = -24
    d = 22
    c1x = 128 - d * math.cos(math.radians(alpha))
    c1y = 128 - d * math.sin(math.radians(alpha))
    c2x = 128 + d * math.cos(math.radians(alpha))
    c2y = 128 + d * math.sin(math.radians(alpha))
    r_o, r_i = 86, 54
    r_m = (r_o + r_i) / 2  # 70
    phi = math.degrees(math.acos(d / r_m))  # 71.7 deg
    gap = 28
    a = arc_band_fillet(c1x, c1y, r_o, r_i, alpha + phi + gap, alpha + 360 + phi - gap, r_tip=7)
    b = arc_band_fillet(c2x, c2y, r_o, r_i, alpha + (180 + phi) + gap, alpha + 360 + (180 + phi) - gap, r_tip=7)
    # Inner clear radius = 54 - 22 = 32 -> spark r=17 leaves 15-unit gap!
    c = circle_path(128, 128, 17)
    return [("a", a), ("b", b), ("c", c)]


def c1_interlock_u_pair():
    """Two interlocking U-loops (rotated 180 deg) hugging an active core spark ('working together')."""
    # In unrotated frame: U1 centered at (128 - 32, 128 - 22) = (96, 106), rm=42, w=26 (ro=55, ri=29).
    # U1 top leg (y=106-42=64) extends leg_out=68 -> x=164.
    # U1 bottom leg (y=106+42=148) -> wait: U2 is 180 deg rotated around (128,128): centered at (160, 150)!
    # U2 top leg (y=150-42=108)! U1 bottom leg is at y=148, U2 top leg is at y=108! Gap = 40 - 26 = 14!
    # Wait: U1 top leg (y=64) vs U2 top leg (y=108): gap = 44 - 26 = 18!
    # And right at center (128,128): U1 bottom leg y=148 (edges 135..161) and U2 top leg y=108 (edges 95..121) -> gap = 135-121 = 14!
    # What if we shorten the inner legs (leg_in = 36) so (128,128) opens into a generous pocket for an orange spark (r=18)?!
    # Let's check! With ux=94, uy=102, rm=44, w=26 (ro=57, ri=31):
    # U1 outer leg at y=58, U2 outer leg at y=198.
    # U1 inner leg at y=146 (edges 133..159), U2 inner leg at y=110 (edges 97..123).
    # Wait: if leg_in stops at x = 114 (leg_in=20), then around (128,128) the pocket is bounded by y=58+13=71 and y=198-13=185, and x from 94 to 162 -> huge central diamond/circle!
    # Even cleaner: make U1 inner leg short (leg_in=14) and U2 inner leg short (leg_in=14) -> both hook past each other or cradle a central r=20 spark!
    # Wait: if leg_in=22, x_tip of U1 inner leg is 94+22=116, y=146 (dist to 128,128 is sqrt(12^2+18^2)=21.6! Wait: 21.6 - 13(rc) = 8.6 -> too close to r=20!).
    # So make leg_in = 6 (just past the semicircle)! Or increase uy offset to 30 (uy=98, rm=42 -> U1 inner leg at y=140, U2 inner leg at y=116? Wait: uy=98 means U1 inner y=140, U2 uy=158 -> U2 inner y=116 -> closer!).
    # Wait: to widen center pocket, DECREASE uy offset or INCREASE rm?
    # U1 inner y = (128 - dy) + rm. U2 inner y = (128 + dy) - rm.
    # Difference = 2*(rm - dy)!
    # So we want rm - dy LARGE (say rm=48, dy=20 -> inner y at 128+28=156 and 128-28=100 -> gap between centerlines = 56, minus w=26 = 30 clear!!)!
    # Wait: if U1 outer y = 128-20-48 = 60, U2 inner y = 100 -> gap between U1 outer and U2 inner = 40 - 26 = 14!
    # Check that!! dy=20, rm=48, w=24 ->
    #   U1 outer y = 60
    #   U2 inner y = 100  (center-to-center 40, clear gap 16!)
    #   U1 inner y = 156  (center-to-center 56 from U2 inner, clear gap 32!)
    #   U2 outer y = 196  (center-to-center 40 from U1 inner, clear gap 16!)
    # In the 32-unit clear central channel, a r=16? No, 32 clear means radius 16 touches! To fit an r=18 spark with 14-unit gap, shorten leg_in!
    # With leg_in = 14 (from ux=86 -> tip at x=100, dist to 128,128 = sqrt(28^2+28^2)=39.6 -> minus rc=12 = 27.6 from center -> r=15 spark? No, let's test leg_out=78, leg_in=14, and ALSO test a 2-piece without dot vs with spark outside/inside!).
    a = u_arch_path(86, 108, leg_out=76, leg_in=14, rm=48, w=24, rot_deg=-32)
    b = u_arch_path(86, 108, leg_out=76, leg_in=14, rm=48, w=24, rot_deg=148)
    c = circle_path(128, 128, 16)
    return [("a", a), ("b", b), ("c", c)]


def c2_interlock_u_clean():
    """Interlocking U-loops tilted -30 deg with spark in the center-pocket (wider rm=50, w=24)."""
    # dy=18, rm=50, w=22 -> outer=60, inner=160; U2 inner=96, outer=196 -> gaps: 14, 42, 14!
    # Wait: clear central height = 64 - 22 = 42 -> fits r=12 with 9px? No, with leg_in=10, inner tips stay far back!
    a = u_arch_path(86, 110, leg_out=76, leg_in=8, rm=50, w=24, rot_deg=-35)
    b = u_arch_path(86, 110, leg_out=76, leg_in=8, rm=50, w=24, rot_deg=145)
    c = circle_path(128, 128, 18)
    return [("a", a), ("b", b), ("c", c)]


def c3_folded_orbit():
    """Continuous circular-to-diagonal folded orbital ribbon + active spark (abstracted @ / cycle)."""
    # Outer C-embrace from 45 -> 295 (R=104..72, t=32) at (126,128)
    # Wait: what if the top-right continues inward into a tilted diagonal bridge, while a second counter-arc hugs bottom-right?
    # Let's build a sleek 3-part kinetic orbital loop:
    # Part A (Navy): Bold left-top arc R=106..74 from 135 -> 315 (180 deg)
    # Part B (Cyan): Bold right-bottom arc R=106..74 from 335 -> 115? No, we saw broken rings look like spinners.
    # Instead, make Part B a **solid circular core or inner J-hook** that curves FROM the right INTO the center,
    # and Part C an **active orbital diamond/circle** completing the loop!
    # Wait: let's test an **abstract orbital infinity / twisted ribbon**:
    # Two curved S-waves? Let's make an unmistakable **orbital knot / Möbius triangle-circle**!
    # Actually let's test **Dynamic Wave-Orbit**:
    # An outer open circular arc (R=106..74, 220 deg) + an inner diagonal rising curve (S-bridge) + a crisp orange spark at the apex!
    cx, cy = 124, 130
    outer = arc_band_fillet(cx, cy, 104, 72, 35, 290, r_tip=7)
    # Inner rising wave: a clean J-curve centered around (134, 130) sweeping from bottom-left (160 deg) around bottom to right (20 deg)
    # AND curving up toward the orange spark!
    inner = arc_band_fillet(128, 130, 56, 26, 355, 200, r_tip=6)
    # Wait: that's very close to '01-orbital-relay' from v3. Let's NOT repeat v3's 01!
    # What about a **clean circular embrace + 45° modular chevron/bridge inside** (like a 'fix/check/forward' spark inside an orbit)?
    # No, chevrons are common in tech. Let's stick to pure orbital/loop geometry!
    # What about **Two nested eccentric arcs facing opposite** (like an abstract yin-yang / S-circuit without touching)?
    # Upper-left arc: center (114, 114), R=84..52, 135 -> 335 (200 deg)
    # Lower-right arc: center (142, 142), R=84..52, 315 -> 155 (200 deg) -> check if they overlap or interleave!
    # Wait: dist between (114,114) and (142,142) = sqrt(28^2+28^2) = 39.6. With R_in=52, R_out=84, they intersect cleanly like a diagonal Venn!
    # Let's weave them cleanly with a 15-unit gap just like b1-woven-rings, EXCEPT open (each is 230 deg instead of 296 deg) -> an open **Kinetic Infinity / S-Orbit**!
    c1x, c1y = 104, 104
    c2x, c2y = 152, 152
    # dist = sqrt(48^2+48^2) = 67.88 -> R_out=78, R_in=48 (t=30), R_m=63
    # Half-dist = 33.94 -> cos(phi) = 33.94/63 -> phi = 57.4 deg
    # Axis is +45 deg!
    # Let's make an open S-weave (without a closed loop at top-right/bottom-left, or with an orange spark at the upper-right tip)!
    # Wait: let's test the clean diagonal woven infinity-pair + orange spark!
    a = arc_band_fillet(c1x, c1y, 78, 48, 105, 345, r_tip=7)
    b = arc_band_fillet(c2x, c2y, 78, 48, 285, 165, r_tip=7)
    # Wait: check collision! At 345 deg on c1: (104+75, 104-20) = (179, 84).
    # On c2 at 285 deg: (152+20, 152-75) = (172, 77). COLLIDES!
    # To avoid collision, use woven gap around 345/285 OR keep c1 (115->315) and c2 (295->135)!
    a = arc_band_fillet(c1x, c1y, 78, 48, 125, 320, r_tip=7)
    b = arc_band_fillet(c2x, c2y, 78, 48, 305, 140, r_tip=7)
    # Wait: at 125 deg on c1: (104-45, 104+64) = (59, 168). On c2 at 140: (152-60, 152+50) = (92, 202) -> dist ~ 47!
    # At 320 deg on c1: (104+60, 104-50) = (164, 54). On c2 at 305: (152+45, 152-64) = (197, 88) -> dist ~ 47!
    # What about inside? At 125..320, c1 is strictly top-left of the diagonal; c2 (305..140) is strictly bottom-right!
    # Add a central warm orange core (r=18) right between them at (128,128)? Wait: dist from (128,128) to c1=(104,104) is 33.9 < 48 (c1 inner radius!), so (128,128) is inside BOTH! Wait: 48 - 33.9 = 14.1 clear radius -> too tight for r=18.
    # Instead, put spark at (128, 128) with c1/c2 R_in=54, R_out=84 -> 54-34=20, OR put two sparks? No, keep it simple!
    c = circle_path(128, 128, 14)
    return [("a", a), ("b", b), ("c", c)]


def c4_asymmetric_orbit():
    """Bold outer embrace + inner modular L-curve + active spark (clean architectural orbit)."""
    # Think of a fusion of IDSL's circular embrace + modular software architecture:
    # Outer bold 230-deg C-arc (Navy): (122, 128), R=106..72, 48 -> 278
    # Inner modular rounded-corner 90-deg bracket-arc (Cyan) hugging the inside bottom-right,
    # Wait — no, don't go back to Round 1 brackets! Keep it curved & kinetic!
    # What about a **Continuous Spiral / Orbit-9** (a thick outer C that tapers or steps into an inner hook, plus a spark)?
    # Let's test a clean 3-piece **Kinetic Orbit** where:
    # `a` = outer C-arc (R=106..72, 40 -> 265, 225 deg)
    # `b` = opposing inner arc (R=72..40? No, shifted right to (142, 128), R=70..38, 255 -> 75, 180 deg!)
    # `c` = active focal circle (r=20) at (128, 128) or (142, 128)!
    a = arc_band_fillet(118, 128, 102, 68, 45, 275, r_tip=7)
    b = arc_band_fillet(148, 128, 66, 36, 260, 100, r_tip=6)
    c = circle_path(148, 128, 18)
    return [("a", a), ("b", b), ("c", c)]


CANDS = {
    "b1-woven-v2": b1_woven_rings_v2,
    "c1-interlock-u1": c1_interlock_u_pair,
    "c2-interlock-u2": c2_interlock_u_clean,
    "c3-open-weave": c3_folded_orbit,
    "c4-asym-orbit": c4_asymmetric_orbit,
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

        im_g = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_g.encode(), output_width=220, output_height=220))).convert("RGBA")
        im_64 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_b.encode(), output_width=64, output_height=64))).convert("RGBA")
        im_24 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_b.encode(), output_width=24, output_height=24))).convert("RGBA")
        im_16 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_b.encode(), output_width=16, output_height=16))).convert("RGBA")
        thumbs.append((name, im_g, im_64, im_24, im_16))

    W, H, P = 260, 380, 20
    sheet = Image.new("RGB", (len(thumbs) * W + P, H), "#F4F4F1")
    d = ImageDraw.Draw(sheet)
    for i, (name, im_g, im_64, im_24, im_16) in enumerate(thumbs):
        x = P + i * W
        sheet.paste(im_g, (x + 10, 20), im_g)
        sheet.paste(im_64, (x + 25, 260), im_64)
        sheet.paste(im_24, (x + 115, 280), im_24)
        sheet.paste(im_16, (x + 165, 284), im_16)
        d.text((x + 10, 350), name, fill="#222222")
    sheet_path = os.path.join(out, "explore-r2-v5.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
