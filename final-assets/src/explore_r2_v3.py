"""Explore Round-2 v3: distinctive abstract marks honoring old-references DNA and avoiding BD IT clichés."""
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
    """Circular arc band from deg_start to deg_end (CW) with clean radial ends and small corner fillets."""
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


def cand1_orbital_relay():
    """Outer C-embrace + sweeping diagonal kinetic J-loop that threads into the core + upper-right spark."""
    # Outer C-embrace centered at (118, 134): R=102..68 (t=34), sweeping 40 -> 288 deg (open top-right)
    cx, cy = 118, 134
    outer = arc_band_fillet(cx, cy, 102, 68, 38, 286, r_tip=7)
    # Inner orbital loop sweeping from bottom-center around the core and curving upward-right:
    # Let's build a sleek tangent J-hook entering from the right (around 15 deg) curving under and up!
    # Wait: centered at (128, 134) R=52..22 (t=30) from 180 -> 380 (bottom-half? No, 180->360 is top half!).
    # Let's make an inner arc that faces opposite (opening bottom-left) or curls cleanly from bottom-right up to center!
    # Better: inner curved ribbon built from two tangent arcs:
    # Lower bowl at (126, 134) R=50..20 from 355 -> 165 deg (bottom-right to left), PLUS a crisp diagonal extension!
    # Or simple clean open arc at (130, 134) R=50..20 from 345 -> 195 deg (210 deg open at top-left, cradling the center)
    # Wait: let's test an S-flow entering from top-right to bottom-left inside the C!
    # Center (120, 134), upper-left inner arc + lower-right inner arc? No, let's avoid literal 'S'.
    # What if the inner piece is a clean tilted rounded-hook (an abstract 'i/d' curve) pointing up-right toward the spark?
    # Inner arc at (122, 134) R=52..22 from 135 -> 325 deg (arcs over top-left to top-right),
    # and the spark sits at the focal point (186, 68) or inside at (122, 134)!
    # Wait: putting inner arc 15 -> 205 (bottom bowl) + spark at (186, 74) creates an upward-right diagonal energy!
    inner = arc_band_fillet(cx, cy, 52, 22, 10, 210, r_tip=6)
    sp = polar(cx, cy, 85, 326)  # right in the upper-right gap between 286 and 38 deg!
    spark = circle_path(sp[0], sp[1], 21)
    return [("a", outer), ("b", inner), ("c", spark)]


def cand2_offset_rings():
    """Eccentric interlocking open rings (echoing old-references outer C + upper-right cycle) + active spark."""
    # Large outer C-embrace centered at (112, 136), R=96..64 (t=32), sweeping 32 -> 296 deg
    c1x, c1y = 112, 136
    outer = arc_band_fillet(c1x, c1y, 96, 64, 32, 296, r_tip=7)
    # Emerging secondary cycle ring centered at upper-right (166, 86), R=68..40 (t=28)!
    # Check where they would cross! Distance between (112,136) and (166,86) = sqrt(54^2 + 50^2) = 73.6.
    # Let's choose the sweep of Ring 2 so it sits cleanly inside/outside Ring 1's opening WITHOUT overlapping!
    # At (166, 86), outer tip of Ring 1 at 296 deg is (112 + 96*cos(296), 136 + 96*sin(296)) = (154, 49.7).
    # Lower tip of Ring 1 at 32 deg is (112 + 96*cos(32), 136 + 96*sin(32)) = (193.4, 186.9).
    # From (166, 86), angle to (154, 50) is ~ -108 deg (252 deg). Angle to (193, 187) is ~ +75 deg.
    # Wait: inside Ring 1 (at angle ~135 deg from Ring 2), Ring 2 sweeps cleanly INTO the center of Ring 1!
    # Let's trace Ring 2 centered at (162, 90), R=62..34 (t=28), sweeping from 290 -> 145 deg (CW: top-right -> right -> bottom -> bottom-left inside Ring 1)!
    # Let's check collision with Ring 1 (c1=(112,136), R=96..64, ends at 296 and 32):
    # At angle 296 on Ring 1 (top), Ring 1 extends from 96 to 64 -> y=49.7..78.5, x=154..140.
    # On Ring 2 (c2=(162,90), R=62..34), at angle 290 deg: point is (162+21, 90-58) = (183, 32) -> completely clear of (154, 50)! Distance ~34!
    # What about Ring 2 crossing Ring 1 near angle 32 deg of Ring 1?
    # Ring 1 at 32 deg: (193, 187) to (166, 170).
    # Ring 2 bottom at 90 deg: y = 90+62 = 152 (x=162)! Wait: at 60 deg on Ring 2: (162+31, 90+53.7) = (193, 143.7), clear of 187 by 43 units!
    # At 135 deg on Ring 2 (inside Ring 1): (162-44, 90+44) = (118, 134) -> right at the center of Ring 1!
    # WAIT: Ring 2 at 135 deg hits (118,134) (outer R=62) and (138, 114) (inner R=34), completely inside Ring 1's inner hole (r_in=64 -> dist from (112,136) to (118,134) is 6.3, WAY clear of 64)!
    # Let's stop Ring 2 at 165 deg or 180 deg, OR sweep from 285 -> 165 deg (240 deg)!
    # Wait: if Ring 2 sweeps 295 -> 160 (225 deg), then at angle 160 on Ring 2: (162-58, 90+21) = (104, 111), dist to (112,136) is 26 < 64! Completely inside Ring 1's hollow!
    # And where does the 3rd element (the spark) go? Right inside Ring 2's core at (162, 90) (radius 18)! Wait: dist from (162,90) to Ring 1's inner wall (r_in=64 from 112,136) is 73.6 - 64 = 9.6? Wait: (162,90) to (112,136) is sqrt(50^2+46^2)=67.9!
    # So (162,90) is OUTSIDE Ring 1's arc because Ring 1 stops at 296 deg (top) and 32 deg (bottom-right)!
    c2x, c2y = 162, 90
    inner = arc_band_fillet(c2x, c2y, 62, 34, 295, 150, r_tip=6)
    spark = circle_path(c2x, c2y, 18)
    return [("a", outer), ("b", inner), ("c", spark)]


def cand3_s_orbit_bridge():
    """Broken outer ring bridged diagonally through the center by a clean S-curved modular ribbon + spark."""
    # Two outer orbital arcs (145 deg each) tilted along -45 deg axis:
    # Top-left arc: 145 -> 290 deg, R=106..74
    # Bottom-right arc: 325 -> 110 deg, R=106..74
    #Wait: let's build an S-ribbon connecting the center cleanly without touching the outer arcs (gap >= 16)!
    # Actually, what if the outer arc IS connected seamlessly to an inner curved arm? Like two 180-deg rotated spiral arms WITHOUT a center dot?
    # Let's test: two 180-deg rotated stepped orbital arms with a diagonal channel AND a crisp tilted rounded-bar core!
    cx, cy = 128, 128
    a = arc_band_fillet(cx, cy, 106, 74, 130, 295, r_tip=7)
    b = arc_band_fillet(cx, cy, 106, 74, 315, 110, r_tip=7)
    # Central tilted rounded-pill bridge at -45 deg? Or an inner curved wave?
    # Let's make a crisp diagonal capsule from bottom-left (88, 168) to top-right (168, 88) rotated?
    # Wait: test a curved S-bridge! Two tangent quarter-arcs from (-44, 0) through (0,0) to (+44, 0) tilted -35 deg:
    # Even cleaner: a crisp tilted diamond/squircle or rounded bar + dot? Wait: avoid '05-gyro-relay' look!
    # Let's try an inner **curved S-wave** (20 units thick) with a **tilted rounded capsule**!
    # Better: make `c` an inner sweeping S-band between the two outer arcs!
    rm, w = 22, 24
    ro, ri = rm + w / 2, rm - w / 2
    cy1, cy2 = cy - rm, cy + rm
    p0_o, p0_i = polar(cx, cy1, ro, -10), polar(cx, cy1, ri, -10)
    p1_o, p1_i = polar(cx, cy2, ro, 170), polar(cx, cy2, ri, 170)
    s_rib = (
        f"M{n(p0_o[0])} {n(p0_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy1 + ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p1_i[0])} {n(p1_i[1])}"
        f"L{n(p1_o[0])} {n(p1_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy2 - ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p0_i[0])} {n(p0_i[1])}Z"
    )
    return [("a", a), ("b", b), ("c", s_rib)]


def cand4_squircle_orbit():
    """Outer C-embrace + inner sweeping orbital arc cradling a crisp rotated/straight squircle core module."""
    # Combines circular cycle with digital modularity (a rounded-square core instead of a generic circle!)
    cx, cy = 124, 128
    outer = arc_band_fillet(cx, cy, 106, 74, 42, 296, r_tip=7)
    # Inner arc on the right/bottom-right? Or inner arc hugging top-right/right at R=60..32?
    # Let's place inner arc on the right side (285 -> 105? No, 295 -> 65, 130 deg) OR lower-right (340 -> 130):
    # Wait: if outer covers left (42->296), then right opening is 296->42 (106 deg).
    # Put inner arc at R=106..74 covering 316 -> 22? No, that's a broken circle.
    # Instead: put an inner sweeping arc at R=58..30 rotated to cover -60 -> +120? Let's test 240 -> 80?
    # Wait: what if `a` is an upper-left arc + `b` is a lower-right arc forming an open asymmetric orbit around a tilted squircle/rounded-diamond?
    # Let's test outer C (45 -> 295) + inner tilted pill/arc + squircle core at (128, 128)!
    inner = arc_band_fillet(cx, cy, 58, 30, 305, 135, r_tip=6)
    # Rounded square (side 36, rx=10) at center? Wait: inner R_in=30 -> max radius at center is 18!
    # Let's make R_in=36, R_out=64 for inner, so center hole has R=36 -> rounded diamond or square fits with 14-unit gap!
    inner = arc_band_fillet(cx, cy, 62, 34, 300, 125, r_tip=6)
    # Rounded square centered at (124, 128), half-side 16 (32x32), fillet 8
    s = 16
    sq = fillet_path([(cx - s, cy - s), (cx + s, cy - s), (cx + s, cy + s), (cx - s, cy + s)], 8)
    return [("a", outer), ("b", inner), ("c", sq)]


def cand5_helical_three():
    """Three modular stepped orbital arcs spiraling cleanly into a tight 3-fold kinetic cycle (no pinched seams)."""
    # Key fix vs v2's tri-blades: wide parallel channels (~16 units) and clean filleted radial ends instead of overlapping round sausages!
    cx, cy = 128, 128
    parts = []
    # Each module is an L-curved orbital rib: outer arc (R=106..74, 70 deg) + smooth S/inward step?
    # Even cleaner: 3 concentric-stepped arcs? No, 3 identical 120-deg rotated sweeping crescents where outer R=108 tapers/steps cleanly to inner R=46!
    # Wait: earlier we saw 3 equal blades can feel like a pinwheel. What if it's an **asymmetric 2-wing orbit + 1 wedge/spark**?
    # Let's test the 3-wing helical fold with radial filleted tips AND check how clean it looks vs pinwheel clichés.
    r_o, r_i = 106, 74
    w = r_o - r_i  # 32
    r_piv = 56
    r_tm = (r_o + r_i) / 2 - r_piv  # 34
    r_to, r_ti = r_tm + w / 2, r_tm - w / 2  # 50, 18
    for i, role in enumerate(["a", "b", "c"]):
        a0 = i * 120 - 105
        th = a0 + 58  # shorter sweep -> huge clean gap between blades!
        th2 = th + 78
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


def cand6_interlocked_c_orbit():
    """Two offset modular C-hooks facing each other along a diagonal axis (collaborative 'together' loop) + spark."""
    # Think of two curved C-embraces locking together like links in a chain:
    # Hook A (top-left, centered 104, 114): R=78..46 (t=32), sweeping from 125 -> 350 deg (open bottom-right)
    # Hook B (bottom-right, centered 152, 142): R=78..46 (t=32), sweeping from 305 -> 170 deg (open top-left)
    # Wait: check collision! Distance between (104,114) and (152,142) = sqrt(48^2+28^2) = 55.57.
    # Since 55.57 < 78 + 46 (124), they WILL cross! Let's make them cross like a chain link with a clean break!
    # Or make them interlocking at different radii / clean gap:
    # Center 1 = (98, 128), R=76..46 (t=30). Center 2 = (158, 128), R=76..46 (t=30). Distance = 60.
    # For a clean interlocking chain-link look (NO overlap!):
    # Ring 1 sweeps from 45 -> 315 deg (270 deg, open to the right).Wait: at 45 deg: (98+53.7, 128+53.7) = (151.7, 181.7)
    # Ring 2 sweeps from 225 -> 135 deg (270 deg, open to the left)? Wait: Ring 2 at 270 deg is (158, 52), which intersects Ring 1's top arc (center 98,128, dist=sqrt(60^2+76^2)=96.8 > 76! NO intersection at top!).
    # Wait: where DO two circles of R=76 at distance 60 intersect?
    # Midpoint x = 128 -> dx = 30 -> y = 128 +/- sqrt(76^2 - 30^2) = 128 +/- 69.8!
    # So at x=128, y=58.2 and y=197.8!
    # If Ring 1 stops at x=116 on top & bottom (angle ~ -72 and +72 from (98,128)): wait 98 + 76*cos(72) = 121.5.
    # And Ring 2 goes around Ring 1's center! Wait: at 180 deg on Ring 2 (leftmost point of Ring 2): x = 158 - 76 = 82 (inside Ring 1's hollow R_in=46? 98-82=16 < 46! YES!).
    # So Ring 2's left curve passes RIGHT THROUGH the inside of Ring 1 without touching Ring 1's wall, as long as Ring 1 stays open on the right (say 65 -> 295 deg -> x <= 98 + 76*cos(65) = 130? Wait: at 65 deg, Ring 1 outer is at (130, 197), and Ring 2 outer at 120 deg is (120, 194)! TOO CLOSE!).
    # Let's break Ring 1 cleanly at -95 and +95 (half-circle C on left: 95 -> 265 deg? No, 100 -> 260 is too short) OR make a true woven chain with a crisp 16-unit gap around the crossing!
    # Let's compute the exact gap-cut for a woven chain of two rings at (98,128) and (158,128) with R_out=76, R_in=46!
    # Ring 1 (left, c1=(98,128)): goes continuously on the left (say 110 -> 250 deg) AND peeks out on the top/bottom? No, easier:
    # Ring 1 is continuous from 55 -> 305? Wait: where does Ring 2 cross Ring 1?
    # Ring 2 (c2=(158,128)) crosses Ring 1's top near angle -67 deg of Ring 1, and bottom near +67 deg of Ring 1.
    # If Ring 1 goes OVER Ring 2 at the top (so Ring 2 is cut around angle 247 of Ring 2? Let's compute!),
    # and Ring 2 goes OVER Ring 1 at the bottom (so Ring 1 is cut near +67 deg)!
    # Let's calculate exact angles!
    # Crossing point mid-radius R_m = 61: dx = 30 -> y_off = sqrt(61^2 - 30^2) = 53.1.
    # Top crossing at (128, 74.9):
    #   From c1 (98,128): angle = atan2(-53.1, 30) = -60.5 deg (299.5 deg).
    #   From c2 (158,128): angle = atan2(-53.1, -30) = -119.5 deg (240.5 deg).
    # Bottom crossing at (128, 181.1):
    #   From c1 (98,128): angle = +60.5 deg.
    #   From c2 (158,128): angle = +119.5 deg.
    # Look how clean that is:
    # Cut Ring 2 at TOP crossing (+/- 28 deg around 240.5 deg -> gap 212..269 deg)!
    # Cut Ring 1 at BOTTOM crossing (+/- 28 deg around 60.5 deg -> gap 32..89 deg)!
    # Then Ring 1 is one continuous C-arc from 89 -> 360+32? Wait: if Ring 1 is cut at 32..89, it goes from 89 -> 32 (303 deg!). Wait: at 32 deg, Ring 1 tip is on the bottom-right, INSIDE Ring 2's hollow? Let's check: (98+61*cos(32), 128+61*sin(32)) = (149.7, 160.3), distance from c2 (158,128) is 33.3 < 46 (Ring 2's inner radius!!). IT LANDS CLEANLY INSIDE RING 2's HOLLOW!
    # Let's check Ring 2 (cut at 212..269): it goes from 269 -> 212 (303 deg!). At 212 deg, Ring 2 tip is at (158+61*cos(212), 128+61*sin(212)) = (106.3, 95.7), distance from c1 (98,128) is 33.3 < 46 (Ring 1's inner radius!!).
    #WAIT A SECOND!! That math is MAGIC: a true woven 2-ring Mobius/chain link where BOTH rings are 303-degree arcs that pass cleanly over/under each other with exact symmetry, AND we can put a small warm spark/node or let the 3rd accent colour be one of the rings or a central bridge!
    c1x, c1y = 96, 128
    c2x, c2y = 160, 128
    # Distance = 64 -> R_out=78, R_in=48 (t=30), R_mid=63 -> dx=32 -> y_off=sqrt(63^2-32^2)=54.27 -> theta = +/-59.5 deg
    # Top crossing from c1: 300.5 deg; from c2: 239.5 deg.
    # Bottom crossing from c1: 59.5 deg; from c2: 120.5 deg.
    # Cut Ring 1 around 59.5 deg: gap 28..92 -> sweep 92 -> 388 (296 deg)
    # Cut Ring 2 around 239.5 deg: gap 208..272 -> sweep 272 -> 568 (296 deg)
    a = arc_band_fillet(c1x, c1y, 78, 48, 94, 386, r_tip=6)
    b = arc_band_fillet(c2x, c2y, 78, 48, 274, 566, r_tip=6)
    # Wait: what about a 3rd accent element? Let's test without 3rd first, or put a small tilted diamond/circle spark in the center (128,128) where the two rings overlap!
    # At (128,128), distance to c1=(96,128) is 32 (<48!), distance to c2=(160,128) is 32 (<48!).
    # So the exact center (128,128) has an open lens of width 2*(48-32) = 32? Wait: 48 - 32 = 16 radius -> max circle radius 8 leaves 8 gap. Better: increase R_out=84, R_in=54, c1x=92, c2x=164 (dx=36) -> 54-36 = 18; OR keep it pure 2-piece interlocking (and maybe split one into accent, or test pure 2-piece + 3rd spark!). Let's put a 12-radius spark at (128, 128) or test without!
    # Actually let's check dx=28 (c1x=100, c2x=156), R_out=80, R_in=50: inner hole width = 2*(50-28)=44! Plenty of room for a 13-radius core spark!
    c1x, c2x = 100, 156
    a = arc_band_fillet(c1x, 128, 80, 50, 95, 382, r_tip=6)
    b = arc_band_fillet(c2x, 128, 80, 50, 275, 562, r_tip=6)
    c = circle_path(128, 128, 12)
    return [("a", a), ("b", b), ("c", c)]


CANDS = {
    "01-orbital-relay": cand1_orbital_relay,
    "02-offset-rings": cand2_offset_rings,
    "03-s-orbit-bridge": cand3_s_orbit_bridge,
    "04-squircle-orbit": cand4_squircle_orbit,
    "05-helical-three": cand5_helical_three,
    "06-woven-rings": cand6_interlocked_c_orbit,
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
    sheet_path = os.path.join(out, "explore-r2-v3.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
