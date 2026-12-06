"""Explore Round-3 refinements & new concepts across A-family (Orbit) and C-family (Handshake Loop)."""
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
    """Build a right-handed U-arch opening right before rotation, then rotate around (128,128)."""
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

    # Top leg end (out)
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

    # Bottom leg end (in)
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
    """Rotated stadium/pill shape centered at (cx, cy)."""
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


# ---------------- A-FAMILY ----------------
def a1_orbit_polished():
    """Refined Orbit Cycle: tighter rhythm, bolder spark, balanced 34-deg opening."""
    c1x, c1y = 120, 129
    c2x, c2y = 166, 87
    outer = arc_band_fillet(c1x, c1y, 95, 62, 34, 294, r_tip=7)
    inner = arc_band_fillet(c2x, c2y, 66, 35, 294, 156, r_tip=7)
    spark = circle_path(c2x, c2y, 21)
    return [("a", outer), ("b", inner), ("c", spark)]


def a2_orbit_hook_hybrid():
    """A x C Hybrid: A's open C-embrace cradling C's angled modular U-hook + active spark."""
    # Outer C-embrace on left/bottom (120, 129): R=96..64, 34 -> 292
    outer = arc_band_fillet(118, 128, 96, 63, 36, 290, r_tip=7)
    # Inner modular U-hook entering from top-right at -45 deg (pointing bottom-left inside the C)!
    # Wait: let's put the U-hook centered around (166, 92) opening toward top-right (-45 deg) or opening toward bottom-left (135 deg)!
    # If U-hook opens toward top-right (-45 deg), its rounded arch sits inside the C and its legs embrace the orange spark!
    b = u_arch_path(132, 122, leg_out=32, leg_in=32, rm=38, w=26, rot_deg=-45, cap_out="round", cap_in="round")
    #Wait: check bounding box & alignment! Let's place spark right in the U-hook mouth at (172, 82)!
    # Let's compute U-arch center in unrotated frame if we want U centered at (166, 88) rotated around (128,128)?
    # Better: build U-arch rotated around its OWN center (cx_u, cy_u) = (158, 94)!
    # Wait: u_arch_path rotates around (128,128). Let's test exact placement:
    # At (ux=136, uy=128), rot=-45 around (128,128): dx=8, dy=0 -> rotated (128 + 5.66, 128 - 5.66) = (133.7, 122.3).
    # Let's make legs extend +x by 44 -> mouth center at (ux+24, uy) -> rotated: (128 + 32*cos(-45), 128 + 32*sin(-45)) = (150.6, 105.4)!
    # Actually let's place spark at polar(128, 128, 52, -45) = (164.8, 91.2)!
    # Let's verify outer C (116, 128, R=96..63, 36..290) vs U-arch (ux=124, uy=128, rm=42, w=26, leg=42, rot=-45):
    # U-arch outer radius = 42+13 = 55! At ux=124, leftmost point is 124 - 55 = 69 (dist from 116 is 47 < 63, completely inside outer C's inner wall 63 with 16-unit gap!!).
    b = u_arch_path(126, 128, leg_out=42, leg_in=42, rm=41, w=26, rot_deg=-45)
    sp = rot_pt(174, 128, -45)
    spark = circle_path(sp[0], sp[1], 19)
    return [("a", outer), ("b", b), ("c", spark)]


def a3_orbit_wave():
    """Outer C-embrace + sweeping diagonal S-bridge + spark (kinetic continuous circuit)."""
    # Outer C-embrace (120, 128) R=98..66, 36 -> 290
    outer = arc_band_fillet(120, 128, 98, 66, 36, 290, r_tip=7)
    # Inner counter-C arc (136, 128) R=56..28? No, make an inner 220-deg arc at (164, 92) with flat-filleted tips!
    # Wait: what if `b` is a **curved boomerang** (an arc from 310 -> 130 at (164,92) R=66..36, PLUS one tangential straight arm extending slightly)?
    # Even simpler: `a` = outer embrace (118,128, R=96..64, 42..294), `b` = inner embracing arc (166,92, R=64..34, 285..150),
    # EXCEPT `a` and `b` have **crisp 45° diagonal bevel/fillet terminals** matching the diagonal flow!
    # Or test a **nested double-orbit** where `b` sits lower-right and `c` sits upper-right!
    b = arc_band_fillet(162, 96, 66, 36, 295, 165, r_tip=7)
    # Put spark slightly higher-right (like a rising satellite) or centered in b? Centered in b is cleaner; let's test an **open 3-arc cascade**:
    # a = outer C (122, 128, R=98..66, 38..288)
    # b = inner opposing arc (122, 128, R=52..24? No, concentric looks like target)
    # What about tilted **crescent orbit**: `a` (118, 132, R=98..66, 25..275), `b` (156, 94, R=66..36, 260..115), `c` = spark at (156, 94)!
    a = arc_band_fillet(116, 132, 96, 64, 24, 278, r_tip=7)
    b = arc_band_fillet(156, 92, 66, 36, 265, 120, r_tip=7)
    c = circle_path(156, 92, 20)
    return [("a", a), ("b", b), ("c", c)]


# ---------------- C-FAMILY ----------------
def c1_handshake_bold():
    """Refined Handshake Loop: bolder 32-unit strokes, tighter footprint, punchier 16 px core."""
    # dy=22, w=32 -> gap between U1_outer and U2_inner = 2*22 - 32 = 12 -> let's use dy=23, w=32 (gap=14!)
    # uy = 128 - 23 = 105. rm = 48 (inner legs at 105+48=153 and 151-48=103 -> clear=50-32=18? Wait: 153-103=50, minus 32=18!).
    # Wait: leg_in = 4 keeps inner tips well back from (128,128)!
    # Check distance from (128,128) to inner tip (ux+4, 105+48=153): if ux=84 -> (88, 153), dist = sqrt(40^2+25^2) = 47.2, minus rc=16 = 31.2!
    # Spark r=20 leaves 11.2 gap to tips and 25-16 = 9? Wait: dist from (128,128) to inner leg line y=153 is 25, minus 16 = 9!
    # Wait: earlier with rm=50, dy=22, w=30 -> U1_inner = 106+50 = 156 -> 156-128 = 28 -> 28-15 = 13 clear?
    # Actually at x=128, the inner leg ONLY goes to ux + leg_in = 84 + 6 = 90! It NEVER reaches x=128!
    # The circle at (128,128) only nears the TIP at (90, 156), which is sqrt(38^2+28^2)=47.2 away! Minus rc=15 = 32.2!
    # So r=19 spark has 32.2 - 19 = 13.2 clear gap!! Let's check outer leg: y = 106 - 50 = 56 -> dist = 72 - 15 = 57!
    a = u_arch_path(84, 105, leg_out=72, leg_in=6, rm=49, w=31, rot_deg=-45)
    b = u_arch_path(84, 105, leg_out=72, leg_in=6, rm=49, w=31, rot_deg=135)
    c = circle_path(128, 128, 20)
    return [("a", a), ("b", b), ("c", c)]


def c2_clasped_clutch():
    """C2 Clasped Cycle: tighter interlocking hook-arms hugging the core in a compact circular-square silhouette."""
    # Here, instead of long straight outer legs sticking out, each hook wraps closer around the core
    # AND the outer tip has a clean modular bevel/fillet (`cap_out="flat"` with r_tip=7)!
    a = u_arch_path(88, 106, leg_out=58, leg_in=14, rm=48, w=30, rot_deg=-45, cap_out="flat", cap_in="round", r_tip=7)
    b = u_arch_path(88, 106, leg_out=58, leg_in=14, rm=48, w=30, rot_deg=135, cap_out="flat", cap_in="round", r_tip=7)
    c = circle_path(128, 128, 20)
    return [("a", a), ("b", b), ("c", c)]


def c3_pill_bridge():
    """C3 Kinetic Bridge: two diagonal U-loops bridged by a tilted rounded-capsule spark along the clasp axis."""
    # Instead of a static round dot in the center, the central orange spark is a **tilted stadium pill**
    # aligned at +45 deg (perpendicular to the -45 deg U-axis, acting as the locking key/pin!) or -45 deg (flow bridge)!
    # Let's test +45 deg (bridging between the two inner hooks) vs -45 deg (flowing along the central channel)!
    a = u_arch_path(82, 104, leg_out=72, leg_in=4, rm=50, w=30, rot_deg=-45)
    b = u_arch_path(82, 104, leg_out=72, leg_in=4, rm=50, w=30, rot_deg=135)
    # Tilted pill along -45 deg (flowing cleanly inside the central channel between the two hooks!)
    c = pill_rot(128, 128, half_len=18, r=16, deg=-45)
    return [("a", a), ("b", b), ("c", c)]


def c4_curved_handshake():
    """C4 Orbital Handshake: two 180-deg J-crescent hooks (outer circular arcs + straight inner lock) around core."""
    # True fusion of A's curved silhouette + C's diagonal handshake!
    # Hook A: outer circular arc (R=104..72, t=32) sweeping 135 -> 290 deg, turning smoothly or ending with an inner hook?
    # Wait: let's build two **boomerang/comma arcs** (like a curved U-hook whose outer back is a big circular arc R=104):
    # Actually let's try two offset semicircular C-hooks tilted -45 deg, where the outer leg is CURVED along R=104!
    # Even simpler: two 180-deg rotated **hooked arcs** from (128,128):
    # Outer arc R=104..72 from 125 -> 275 deg, PLUS an inner concentric hook or tangent return!
    # Let's test tangent J-hook (like explore_r2 v2's twin-orbit-hooks, EXCEPT with clean 15-unit gaps, NO pinched waist, and a bold r=21 spark!):
    cx, cy = 128, 128
    r_o, r_i = 104, 72
    w = r_o - r_i  # 32
    r_piv = 56
    r_tm = (r_o + r_i) / 2 - r_piv  # 32
    r_to, r_ti = r_tm + w / 2, r_tm - w / 2  # 48, 16
    start_deg = 175
    th = 292
    th2 = th + 120  # 412 -> 52 deg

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
    return [("a", j_hook(0)), ("b", j_hook(180)), ("c", c)]


def c5_diamond_core_u():
    """C5 Modular Spark: two 45-deg U-loops (rounded-square outer tips) cradling a rounded-diamond core."""
    a = u_arch_path(84, 105, leg_out=70, leg_in=6, rm=49, w=30, rot_deg=-45, cap_out="round", cap_in="round")
    b = u_arch_path(84, 105, leg_out=70, leg_in=6, rm=49, w=30, rot_deg=135, cap_out="round", cap_in="round")
    # Rounded square rotated 45 deg (half-diag ~ 23) -> rounded diamond matching the 45-deg channels!
    s = 16
    pts = [(128, 128 - 24), (128 + 24, 128), (128, 128 + 24), (128 - 24, 128)]
    c = fillet_path(pts, 8)
    return [("a", a), ("b", b), ("c", c)]


CANDS = {
    "a1-orbit-polish": a1_orbit_polished,
    "a2-orbit-hook": a2_orbit_hook_hybrid,
    "a3-orbit-tilt": a3_orbit_wave,
    "c1-handshake-bold": c1_handshake_bold,
    "c2-clasped-clutch": c2_clasped_clutch,
    "c3-pill-bridge": c3_pill_bridge,
    "c4-curved-hook": c4_curved_handshake,
    "c5-diamond-core": c5_diamond_core_u,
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

    cols = 4
    rows = (len(thumbs) + cols - 1) // cols
    W, H, P = 240, 350, 20
    sheet = Image.new("RGB", (cols * W + P, rows * H + P), "#F4F4F1")
    d = ImageDraw.Draw(sheet)
    for i, (name, im_g, im_64, im_24, im_16) in enumerate(thumbs):
        r, c = divmod(i, cols)
        x = P + c * W
        y = P + r * H
        sheet.paste(im_g, (x + 10, y + 10), im_g)
        sheet.paste(im_64, (x + 20, y + 230), im_64)
        sheet.paste(im_24, (x + 105, y + 250), im_24)
        sheet.paste(im_16, (x + 150, y + 254), im_16)
        d.text((x + 10, y + 315), name, fill="#222222")
    sheet_path = os.path.join(out, "explore-r3.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
