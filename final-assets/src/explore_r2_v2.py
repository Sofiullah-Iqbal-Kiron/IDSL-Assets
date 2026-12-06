"""Explore Round-2 v2 abstract logo candidates: sharper modular geometry, crisp gaps, kinetic cycles."""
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


def arc_band_fillet(cx, cy, r_out, r_in, deg_start, deg_end, r_tip=6):
    """Circular arc band from deg_start to deg_end (CW) with clean radial ends and small corner fillets."""
    sweep = (deg_end - deg_start) % 360
    if sweep == 0:
        sweep = 360
    # Offset angles slightly for corner fillets along radial edges
    t = r_out - r_in
    r_tip = min(r_tip, t * 0.45)
    # Use radial inset for start/end fillet along outer and inner arcs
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


def cand1_embrace_loop():
    """Abstract evolution of old-references: outer C-embrace + inner S/cycle ribbon + separate upper-right orbital spark."""
    # Outer C-embrace centered slightly left-down (122, 130), R=106..72 (width 34), open from -62 to +32 deg -> sweep 32..298
    outer = arc_band_fillet(122, 130, 106, 72, 32, 298, r_tip=7)
    # Inner modular kinetic loop: two opposing curved bars or clean S-wave centered at (122, 130)
    # Let's build a sleek diagonal S-wave (from bottom-left inside to top-right) or concentric C-hook!
    # Concentric inner arc (R=56..26) sweeping from 140 deg to 340 deg (leaving open bottom-right, facing opposite)?
    # Better: S-wave made of two tangent circular arcs with crisp r_tip=6 flat-ish ends!
    cx, cy = 122, 130
    rm, w = 23, 24
    ro, ri = rm + w / 2, rm - w / 2  # 35, 11
    cy1, cy2 = cy - rm, cy + rm  # 107, 153
    rc = 6
    # Upper C from -15 deg CCW to 90 deg; Lower C from 270 deg CW to 165 deg
    p0_o = polar(cx, cy1, ro, -15)
    p0_i = polar(cx, cy1, ri, -15)
    p1_o = polar(cx, cy2, ro, 165)
    p1_i = polar(cx, cy2, ri, 165)
    s_rib = (
        f"M{n(p0_o[0])} {n(p0_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy1 + ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p1_i[0])} {n(p1_i[1])}"
        f"L{n(p1_o[0])} {n(p1_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy2 - ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p0_i[0])} {n(p0_i[1])}Z"
    )
    # Upper-right orbital spark clearly separated (gap ~ 18 units from outer tip and inner S!)
    # Outer tip at 298 deg on R=106 -> (122+50, 130-93.6) = (172, 36).
    # Put spark at polar(122, 130, 89, 330) -> (122+77, 130-44.5) = (199, 85.5), radius 20 -> gap to 298 deg is ~26 deg (~40 units arc)!
    # Wait: gap to 32 deg is ~62 deg -> plenty of room on both sides!
    sp = polar(122, 130, 89, 340)
    spark = circle_path(sp[0], sp[1], 20)
    return [("a", outer), ("b", s_rib), ("c", spark)]


def cand2_orbit_crescent():
    """Outer C-embrace + inner kinetic wave + orbiting arc-node (no S-letter literalism, pure motion)."""
    outer = arc_band_fillet(122, 130, 106, 72, 38, 294, r_tip=7)
    # Inner modular crescent/hook + counter-arc forming an implied cycle inside the C
    # Inner arc A (upper-left to center): R=56..26 from 165 to 350
    inner = arc_band_fillet(122, 130, 56, 26, 155, 345, r_tip=6)
    # Active orbital arc/spark on the upper-right opening (R=106..72 from 314 to 18) + small inner dot? No, keep 3 pieces!
    # What if piece 3 is a bold tilted pill/circle at the upper-right, AND piece 2 flows diagonally across the center?
    # Let's try piece 2 as a tilted sweeping bridge (arc from 140 to 320 at R=56..26) + piece 3 as orbital crescent (316 to 16)
    c_arc = arc_band_fillet(122, 130, 106, 72, 316, 14, r_tip=7)
    return [("a", outer), ("b", inner), ("c", c_arc)]


def cand3_twin_orbit_hooks():
    """Two identical 180-deg rotated modular orbital hooks with crisp gaps, spiraling around a central spark."""
    # Each hook: outer arc R=106..72 from 195 to 335, curving smoothly inward around pivot r_piv=52 to 95 deg
    # Wait: make sure the two hooks NEVER touch!
    # Hook A ends at angle 335+100 = 75 deg at center? Let's trace carefully:
    # Center (128,128). Pivot C2 at (r_piv=54, th=332). Midline turn radius = 89 - 54 = 35.
    # Outer edge of turn r_to = 35+17 = 52, inner r_ti = 35-17 = 18.
    # At th2 = 332 + 110 = 442 (82 deg): tip center is C2 + polar(35, 82) = (128+47.7+4.9, 128-25.3+34.7) = (180.6, 137.4)
    # Wait: distance from (128,128) to tip center is ~53! That leaves a huge open center of radius 36 for the core spark AND keeps Hook A completely clear of Hook B (gap > 20)!
    cx, cy = 128, 128
    r_o, r_i = 106, 72
    w = r_o - r_i
    rc = 7
    r_piv = 54
    r_mid = (r_o + r_i) / 2
    r_tm = r_mid - r_piv  # 35
    r_to, r_ti = r_tm + w / 2, r_tm - w / 2  # 52, 18
    start_deg = 198
    th = 332
    th2 = th + 108  # 440 -> 80 deg

    def one_hook(offset):
        sd = start_deg + offset
        t1 = th + offset
        t2 = th2 + offset
        c2 = polar(cx, cy, r_piv, t1)
        p_so = polar(cx, cy, r_o, sd)
        p_si = polar(cx, cy, r_i, sd)
        p_jo = polar(cx, cy, r_o, t1)
        p_ji = polar(cx, cy, r_i, t1)
        p_eo = polar(c2[0], c2[1], r_to, t2)
        p_ei = polar(c2[0], c2[1], r_ti, t2)
        # Round cap on inner tip, subtle fillet/flat on outer start
        return (
            f"M{n(p_so[0])} {n(p_so[1])}"
            f"A{n(r_o)} {n(r_o)} 0 0 1 {n(p_jo[0])} {n(p_jo[1])}"
            f"A{n(r_to)} {n(r_to)} 0 0 1 {n(p_eo[0])} {n(p_eo[1])}"
            f"A{n(w / 2)} {n(w / 2)} 0 0 1 {n(p_ei[0])} {n(p_ei[1])}"
            f"A{n(r_ti)} {n(r_ti)} 0 0 0 {n(p_ji[0])} {n(p_ji[1])}"
            f"A{n(r_i)} {n(r_i)} 0 0 0 {n(p_si[0])} {n(p_si[1])}Z"
        )

    spark = circle_path(128, 128, 20)
    return [("a", one_hook(0)), ("b", one_hook(180)), ("c", spark)]


def cand4_tri_blades():
    """Three identical 120-deg modular crescent blades curving inward with crisp 16-unit channels."""
    cx, cy = 128, 128
    r_o, r_i = 108, 74
    w = r_o - r_i
    r_piv = 56
    r_tm = (r_o + r_i) / 2 - r_piv  # 35
    r_to, r_ti = r_tm + w / 2, r_tm - w / 2  # 52, 18
    parts = []
    for i, role in enumerate(["a", "b", "c"]):
        a0 = i * 120 - 110
        th = a0 + 68  # short outer sweep so blades have generous gaps!
        th2 = th + 88
        c2 = polar(cx, cy, r_piv, th)
        p_so = polar(cx, cy, r_o, a0)
        p_si = polar(cx, cy, r_i, a0)
        p_jo = polar(cx, cy, r_o, th)
        p_ji = polar(cx, cy, r_i, th)
        p_eo = polar(c2[0], c2[1], r_to, th2)
        p_ei = polar(c2[0], c2[1], r_ti, th2)
        d = (
            f"M{n(p_so[0])} {n(p_so[1])}"
            f"A{n(r_o)} {n(r_o)} 0 0 1 {n(p_jo[0])} {n(p_jo[1])}"
            f"A{n(r_to)} {n(r_to)} 0 0 1 {n(p_eo[0])} {n(p_eo[1])}"
            f"A{n(w / 2)} {n(w / 2)} 0 0 1 {n(p_ei[0])} {n(p_ei[1])}"
            f"A{n(r_ti)} {n(r_ti)} 0 0 0 {n(p_ji[0])} {n(p_ji[1])}"
            f"A{n(r_i)} {n(r_i)} 0 0 0 {n(p_si[0])} {n(p_si[1])}Z"
        )
        parts.append((role, d))
    return parts


def cand5_gyro_relay():
    """Modular orbital loop: two opposing C-cradles + diagonal dynamic link bar/node bridging them."""
    # Outer left C-cradle: R=106..72, 100 -> 260 (left half, 160 deg)
    # Right opposing C-cradle: R=106..72, 280 -> 80 (right half, 160 deg)
    #Wait: symmetric top/bottom gaps make it look like a segmented O. Let's tilt the axis 35 deg AND add an inner diagonal kinetic capsule + spark!
    # Tilt -35 deg:
    a = arc_band_fillet(128, 128, 106, 72, 75, 225, r_tip=7)
    b = arc_band_fillet(128, 128, 106, 72, 255, 45, r_tip=7)
    # Inner diagonal rounded bar / S-connector tilted at -35 deg?
    # Let's try an inner tilted stadium capsule from (-34, 24) to (+34, -24) + a small circle or split!
    # Or make a continuous inner diagonal wave + spark!
    # Actually let's test: 2 tilted orbital cradles (150 deg each) + central tilted rounded rectangle/node or inner arc!
    c = fillet_path([(104, 154), (84, 134), (152, 102), (172, 122)], 12)
    return [("a", a), ("b", b), ("c", c)]


def cand6_nexus_loop():
    """Two interlocked rounded D/C-loops rotated 180 deg + orbital spark (like abstracted ID-S embrace)."""
    # Think of two sturdy geometric U/C-loops facing each other diagonally with crisp rounded corners,
    # interlocking cleanly around a central negative-space cross/core, plus an accent dot or third wedge!
    # Wait: let's build a circular-outer, angular-inner modular loop!
    # Outer perimeter is a circle R=106; inside, two symmetrical orbital arms curve in and lock with an accent spark.
    # Let's try: outer C-embrace (R=106..74, 42 -> 298) + inner diagonal rounded-V/chevron-arc + top-right orbital crescent!
    # Wait: what about a clean **Möbius / Infinity-within-Orbit**?
    # Two tilted concentric pill-rings or an S-curve ribbon + outer C-embrace where the S-ribbon's ends align with the C-embrace!
    # Let's test a 3-piece **Modular Orbital S** inside a broken ring:
    # Top-left arc: R=106..74, 155 -> 310
    # Bottom-right arc: R=106..74, 335 -> 130
    # Wait: that's two long arcs (155 deg each) with 25-deg gaps at top-right and bottom-left.
    # Inside, a tilted diagonal rounded bar/pill connects them or orbits!
    a = arc_band_fillet(128, 128, 106, 72, 145, 305, r_tip=7)
    b = arc_band_fillet(128, 128, 106, 72, 325, 125, r_tip=7)
    # Inner kinetic diamond/pill + dot? Let's put an inner concentric S-wave or tilted node!
    c = circle_path(128, 128, 32)
    return [("a", a), ("b", b), ("c", c)]


CANDS = {
    "01-embrace-loop": cand1_embrace_loop,
    "02-orbit-crescent": cand2_orbit_crescent,
    "03-twin-orbit-hooks": cand3_twin_orbit_hooks,
    "04-tri-blades": cand4_tri_blades,
    "05-gyro-relay": cand5_gyro_relay,
    "06-nexus-loop": cand6_nexus_loop,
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
        with open(os.path.join(out, f"{name}.svg"), "w") as f:
            f.write(svg_doc(body_b, title=name))

        im_g = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=doc_g.encode(), output_width=220, output_height=220))).convert("RGBA")
        im_b = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg_doc(body_b).encode(), output_width=120, output_height=120))).convert("RGBA")
        thumbs.append((name, im_g, im_b))

    W, H, P = 260, 400, 20
    sheet = Image.new("RGB", (len(thumbs) * W + P, H), "#F4F4F1")
    d = ImageDraw.Draw(sheet)
    for i, (name, im_g, im_b) in enumerate(thumbs):
        x = P + i * W
        sheet.paste(im_g, (x + 10, 20), im_g)
        sheet.paste(im_b, (x + 60, 255), im_b)
        d.text((x + 10, 382), name, fill="#222222")
    sheet_path = os.path.join(out, "explore-r2-v2.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
