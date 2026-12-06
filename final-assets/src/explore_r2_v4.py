"""Explore Round-2 v4: refined Offset Rings, Woven Rings, and 4 fresh Concept C directions."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import circle_path, fillet_path, n, svg_doc  # noqa: E402

BLACK = "#111111"
TONES = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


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


def a1_offset_rings_refined():
    """Refined Offset Rings: tighter near-square optical centering, uniform gaps, bolder 16px spark."""
    # Shift c1 slightly to (116, 134), R=94..62 (t=32), sweep 32 -> 296
    # Shift c2 to (162, 92), R=64..34 (t=30), sweep 295 -> 150
    # Wait: check overall bounding box so it sits dead-center in 256x256!
    # Leftmost of c1 = 116-94 = 22. Rightmost of c2 = 162+64 = 226. (22+226)/2 = 124 (nudge +4 -> 120, 166)!
    # Topmost of c2 = 92-64 = 28. Bottommost of c1 = 134+94 = 228. (28+228)/2 = 128! EXACT!
    c1x, c1y = 120, 134
    c2x, c2y = 166, 92
    # Check collision: dist = sqrt(46^2 + 42^2) = 62.3
    # c1 tip at 296 deg: (120+41.3, 134-84.5) = (161.3, 49.5); inner (120+27.2, 134-55.7) = (147.2, 78.3)
    # c2 at 295 deg: (166+27, 92-58) = (193, 34). Gap to (161,50) is ~35!
    # c1 tip at 34 deg: (120+77.9, 134+52.6) = (197.9, 186.6)
    # c2 at 150 deg: (166-55.4, 92+32) = (110.6, 124). Dist to c1=(120,134) is 13.7 << 62 (completely inside c1!).
    # Wait: check c2 crossing c1's opening between 296 and 34 deg:
    # Angle of c2=(166,92) from c1=(120,134) is atan2(-42, 46) = -42.4 deg (317.6 deg)!
    # At 30..45 deg on c2 (bottom-right of c2): (166+45, 92+45) = (211, 137) -> y=137, way above c1's 34 deg tip at y=186!
    # And spark at c2=(166, 92): r=20 -> gap to c2 inner (r=34) is 14; dist to c1 inner wall (closest at 317.6 deg is open!)
    outer = arc_band_fillet(c1x, c1y, 94, 62, 34, 296, r_tip=7)
    inner = arc_band_fillet(c2x, c2y, 64, 35, 296, 152, r_tip=7)
    spark = circle_path(c2x, c2y, 20)
    return [("a", outer), ("b", inner), ("c", spark)]


def b1_woven_rings_diag():
    """Woven interlocking rings tilted at -25 deg for kinetic lift, compact square footprint, bolder core."""
    # Two rings centered along -24 deg axis: offset = (+/- 24, -/+ 11) -> dist = 52.8
    # Wait: let's calculate exact woven cuts along angle alpha = -25 deg!
    # Easier: build horizontal rings centered at (-d, 0) and (+d, 0) around (128,128), then rotate points or rotate angles by -25 deg!
    # Let's use d = 24 (c1 at dist 24 along 155 deg, c2 along -25 deg -> (-21.8, +10.1) and (+21.8, -10.1))!
    alpha = -22  # tilt angle in deg
    d = 24
    c1x = 128 - d * math.cos(math.radians(alpha))
    c1y = 128 - d * math.sin(math.radians(alpha))
    c2x = 128 + d * math.cos(math.radians(alpha))
    c2y = 128 + d * math.sin(math.radians(alpha))
    r_o, r_i = 84, 52  # thickness 32!
    r_m = (r_o + r_i) / 2  # 68
    # Crossing angle relative to connecting axis: cos(phi) = d / r_m = 24 / 68 -> phi = 69.3 deg
    phi = math.degrees(math.acos(d / r_m))  # 69.3 deg
    # In horizontal frame (alpha=0):
    # c1 crosses top at -phi = -69.3, bottom at +phi = +69.3.
    # c2 crosses top at -180+phi = -110.7 (249.3), bottom at 180-phi = 110.7.
    # Cut c1 around bottom (+phi + alpha) by +/- 30 deg -> gap [phi+alpha-30, phi+alpha+30]
    # Cut c2 around top (249.3 + alpha) by +/- 30 deg -> gap [249.3+alpha-30, 249.3+alpha+30]
    gap = 32
    a = arc_band_fillet(c1x, c1y, r_o, r_i, alpha + phi + gap, alpha + 360 + phi - gap, r_tip=7)
    b = arc_band_fillet(c2x, c2y, r_o, r_i, alpha + (180 + phi) + gap, alpha + 360 + (180 + phi) - gap, r_tip=7)
    # Center lens clear radius = r_i - d = 52 - 24 = 28! Wait: 28 gives room for r=15 spark (gap 13)!
    # Let's check r=15 at 16px: 15/256 * 16 = 0.94 radius (1.9 px diameter) -> clear! Let's try r=15.
    c = circle_path(128, 128, 15)
    return [("a", a), ("b", b), ("c", c)]


def c1_spiral_step():
    """Three-stage concentric kinetic spiral stepping inward cleanly to an active core spark."""
    cx, cy = 128, 128
    # Stage 1 (Navy): outer arc R=106..74 (t=32) from 70 -> 285 deg (215 deg sweep, bottom-right around left to top-right)
    a = arc_band_fillet(cx, cy, 106, 74, 70, 285, r_tip=7)
    # Stage 2 (Cyan): mid arc R=62..32 (t=30) from 260 -> 115 deg (215 deg sweep, top around right to bottom)
    # Notice: gap between outer R_in=74 and mid R_out=62 is 12! Let's make R_in=76, R_out=60 -> gap 16!
    a = arc_band_fillet(cx, cy, 108, 76, 65, 290, r_tip=7)
    b = arc_band_fillet(cx, cy, 62, 32, 265, 115, r_tip=6)
    # Stage 3 (Orange): active core r=19 (gap to 32 is 13!) OR tilted pill/node? Let's test r=18!
    c = circle_path(cx, cy, 18)
    return [("a", a), ("b", b), ("c", c)]


def c2_kinetic_orbital_s():
    """Two asymmetric curved orbital cradles + central rounded diagonal capsule/spark (modular relay)."""
    # Instead of a uniform S or target, build an asymmetric pair of curved J-hooks (rotated 180 deg)
    # where each hook has a thick outer arc + straight tangential leg along -35 deg, framing a bright orange core!
    # Wait: let's build a thick curved 'hook' from (arc 160 deg) + (straight tangential arm)!
    # Outer circle center (128,128), R=106..74 (t=32).
    # Hook A starts at angle 155 deg, sweeps CW to 300 deg (145 deg), then extends straight tangent to 300 deg? No, straight tangent goes outside!
    # Instead: extend straight INWARD along 300 deg? No, let's do an arched U-hook!
    # Even better: two offset semicircles (U-arches) rotated 180 deg, facing diagonally!
    # Let's try: Arch A at center (114, 114), R=84..52 (t=32), from 135 -> 315 deg (180 deg) PLUS two straight legs extending toward bottom-right!
    # Wait: check how clean two diagonal U-links look!
    # Center of Arch A = (104, 104), direction of legs = +45 deg (down-right), leg length = 42.
    # Rotate 180 around (128,128) -> Arch B centered at (152, 152), legs pointing up-left!
    # Wait: if they face each other, let's offset them laterally perpendicular to 45 deg so their legs pass side-by-side (interlocking like a handshake)!
    # Perpendicular to (+45 deg) is (-45 deg -> (+1, -1)/sqrt(2)):
    # Shift Arch A slightly up-right (+16, -16) and Arch B down-left (-16, +16)?
    # Let's compute! Midpoint of Arch A = (100, 100) + (+18, -18) = (118, 82)? Wait: let's keep it inside 256!
    # Let's test in a clean local coordinate (u along 45 deg, v perp to 45 deg):
    # u_hat = (s, s), v_hat = (s, -s) where s = 1/sqrt(2).
    # Arch A: radius R_m = 46, thickness t = 28 -> R_o = 60, R_i = 32.
    # Center of Arch A semicircle at u = -42, v = -22. Semicircle closes toward -u, legs extend along +u from u=-42 to u=+18 (length 60)!
    # Wait: leg 1 is at v = -22 + 46 = +24! Leg 2 is at v = -22 - 46 = -68!
    # And Arch B (rotated 180): center at u = +42, v = +22, legs extend along -u from u=+42 to u=-18!
    # Leg 1 of B is at v = +22 - 46 = -24! Leg 2 of B is at v = +22 + 46 = +68!
    # Check v positions of all 4 legs (width 28 -> +/-14 around centerline):
    #   B leg 2: v = +68 (+/-14 -> 54..82)
    #   A leg 1: v = +24 (+/-14 -> 10..38)  -> gap to B leg 2 is 54-38 = 16!
    #   B leg 1: v = -24 (+/-14 -> -38..-10) -> gap to A leg 1 is 10 - (-10) = 20!
    #   A leg 2: v = -68 (+/-14 -> -82..-54) -> gap to B leg 1 is -38 - (-54) = 16!
    # WAIT A SECOND! Look at the spacing: 16, 20, 16! ALL FOUR LEGS INTERLOCK PARALLEL WITH ZERO OVERLAP!!
    # AND right in the center (u=0, v=0) between A leg 1 (v=24) and B leg 1 (v=-24) is a 20-unit gap; or shorten the inner legs slightly so a warm Orange core node sits right at (128,128)!
    s = math.sqrt(0.5)

    def uv(u, v):
        return (128 + (u + v) * s, 128 + (u - v) * s)

    def u_arch(u0, v0, length, flip=1, rm=46, w=28):
        # flip=+1: semicircle at u0 facing -u, legs go +u by `length`
        # Let's make outer leg longer (length) and inner leg slightly shorter (length - 20) to frame center?
        # Start with equal length first!
        ro, ri = rm + w / 2, rm - w / 2
        rc = w / 2
        # Points in local (u, v) before flip
        p_t1_o = uv(u0 + flip * length, v0 + flip * ro)
        p_t1_i = uv(u0 + flip * length, v0 + flip * ri)
        p_a1_o = uv(u0, v0 + flip * ro)
        p_a1_i = uv(u0, v0 + flip * ri)
        p_a2_o = uv(u0, v0 - flip * ro)
        p_a2_i = uv(u0, v0 - flip * ri)
        p_t2_o = uv(u0 + flip * length, v0 - flip * ro)
        p_t2_i = uv(u0 + flip * length, v0 - flip * ri)
        # Semicircle goes from a1 to a2 around -u*flip (sweep=0 in screen coords because uv maps +u->(+1,+1), +v->(+1,-1) which is right-handed -> wait: let's check!)
        # u=(1,1), v=(1,-1): det([1,1; 1,-1]) = -2 (left-handed flip!). Let's verify visually or use sweep=1/0 properly!
        return (
            f"M{n(p_t1_o[0])} {n(p_t1_o[1])}"
            f"L{n(p_a1_o[0])} {n(p_a1_o[1])}"
            f"A{n(ro)} {n(ro)} 0 1 1 {n(p_a2_o[0])} {n(p_a2_o[1])}"
            f"L{n(p_t2_o[0])} {n(p_t2_o[1])}"
            f"A{n(rc)} {n(rc)} 0 0 1 {n(p_t2_i[0])} {n(p_t2_i[1])}"
            f"L{n(p_a2_i[0])} {n(p_a2_i[1])}"
            f"A{n(ri)} {n(ri)} 0 1 0 {n(p_a1_i[0])} {n(p_a1_i[1])}"
            f"L{n(p_t1_i[0])} {n(p_t1_i[1])}"
            f"A{n(rc)} {n(rc)} 0 0 1 {n(p_t1_o[0])} {n(p_t1_o[1])}Z"
        )

    a = u_arch(-36, -22, 54, flip=1, rm=44, w=26)
    b = u_arch(36, 22, 54, flip=-1, rm=44, w=26)
    # Wait: let's check bounding box! max |u| = 36+57=93, max |v| = 22+57=79 -> all within +/-121 of 128!
    # Let's add a small accent node at the center or make it 2-piece? Let's test with a tilted rounded capsule or circle at (128,128) or see how the 2 arches look!
    # Actually at (128,128), legs at v=+/-22 have inner edges at v=+/-9 -> gap is 18! Let's make v0 = +/- 26 so inner gap is 26, or put spark on top-right!
    return [("a", a), ("b", b)]


def c3_arc_key_orbit():
    """Asymmetric 3-piece kinetic orbit: embracing C-arc + sweeping counter-arc + active orbital wedge."""
    cx, cy = 128, 128
    # Large outer embrace: R=106..74, sweeping 55 -> 265 deg (left & bottom embrace)
    a = arc_band_fillet(cx, cy, 106, 74, 55, 265, r_tip=7)
    # Inner sweeping arc hugging right & top-right? Wait: what if `b` is at R=78..46 (interlocking offset) or R=62..30?
    # Let's make `b` an outer-to-inner orbital curve: R=106..74 on top-right (288 -> 25 deg),
    # and `c` an inner core bridge/arc at R=58..28 (345 -> 165 deg)!
    b = arc_band_fillet(cx, cy, 58, 28, 340, 175, r_tip=6)
    c = arc_band_fillet(cx, cy, 106, 74, 286, 28, r_tip=7)
    return [("a", a), ("b", b), ("c", c)]


def c4_eclipse_loop():
    """Two nested kinetic arcs (large C + tilted inner capsule loop) cradling an offset active spark."""
    # Large C-embrace centered at (120, 128), R=104..72, 48 -> 312 deg
    # Inner tilted loop/crescent centered at (136, 128), R=56..26, 220 -> 140?
    # Let's try an asymmetric 3-band vortex where one piece is a crisp circular arc, one is a stepped J-hook, and one is a spark!
    cx, cy = 126, 128
    a = arc_band_fillet(cx, cy, 106, 74, 42, 268, r_tip=7)
    b = arc_band_fillet(cx, cy, 60, 28, 220, 80, r_tip=6)
    # Active orange node/capsule completing the top-right arc at R=90 (mid of 106..74) from 290 -> 355 deg!
    c = arc_band_fillet(cx, cy, 106, 74, 290, 355, r_tip=7)
    return [("a", a), ("b", b), ("c", c)]


CANDS = {
    "a1-offset-rings": a1_offset_rings_refined,
    "b1-woven-rings": b1_woven_rings_diag,
    "c1-spiral-step": c1_spiral_step,
    "c2-interlock-u": c2_kinetic_orbital_s,
    "c3-arc-key-orbit": c3_arc_key_orbit,
    "c4-eclipse-loop": c4_eclipse_loop,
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
    sheet_path = os.path.join(out, "explore-r2-v4.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
