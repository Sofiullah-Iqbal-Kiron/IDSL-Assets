"""Explore Round-2 abstract logo candidates for IDSL based on old-references DNA."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import circle_path, n, rot180, svg_doc  # noqa: E402

BLACK = "#111111"
TONES = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


def polar(cx, cy, r, deg):
    rad = math.radians(deg)
    return (cx + r * math.cos(rad), cy + r * math.sin(rad))


def arc_band(cx, cy, r_out, r_in, deg_start, deg_end, cap_start="flat", cap_end="flat"):
    """Thick circular arc band swept clockwise (deg_start -> deg_end in SVG y-down coords).

    deg_end > deg_start sweeps clockwise.
    """
    sweep_deg = (deg_end - deg_start) % 360
    if sweep_deg == 0:
        sweep_deg = 360
    large = 1 if sweep_deg > 180 else 0

    p1_out = polar(cx, cy, r_out, deg_start)
    p2_out = polar(cx, cy, r_out, deg_end)
    p2_in = polar(cx, cy, r_in, deg_end)
    p1_in = polar(cx, cy, r_in, deg_start)
    rc = (r_out - r_in) / 2

    parts = [f"M{n(p1_out[0])} {n(p1_out[1])}"]
    parts.append(f"A{n(r_out)} {n(r_out)} 0 {large} 1 {n(p2_out[0])} {n(p2_out[1])}")
    if cap_end == "round":
        parts.append(f"A{n(rc)} {n(rc)} 0 0 1 {n(p2_in[0])} {n(p2_in[1])}")
    else:
        parts.append(f"L{n(p2_in[0])} {n(p2_in[1])}")
    parts.append(f"A{n(r_in)} {n(r_in)} 0 {large} 0 {n(p1_in[0])} {n(p1_in[1])}")
    if cap_start == "round":
        parts.append(f"A{n(rc)} {n(rc)} 0 0 1 {n(p1_out[0])} {n(p1_out[1])}")
    parts.append("Z")
    return "".join(parts)


def cand1_orbit_embrace():
    """Echoes old-references: outer C-embrace, inner dynamic S-bridge/arc, upper-right orbital spark."""
    # Outer C-embrace open on right (-42 to +42 -> sweep 42 to 318)
    outer = arc_band(126, 128, 108, 74, 42, 318, "round", "round")
    # Inner modular boomerang/hook curving from bottom-center up and left, or S-arc
    # Let's make an inner concentric reverse-C from 210 to 50 at smaller radius
    inner = arc_band(126, 128, 56, 26, 200, 65, "round", "round")
    # Upper-right orbital spark sitting in the opening
    spark = circle_path(198, 72, 22)
    return [("a", outer), ("b", inner), ("c", spark)]


def cand2_orbit_hook():
    """Outer C-embrace + inner swept S-wave hook + orbiting crescent/dot at upper-right."""
    outer = arc_band(124, 128, 108, 74, 40, 312, "round", "round")
    # Inner dynamic S-like ribbon built from two tangent semicircular/arc strokes
    # Upper-left inner bowl (centered 104, 106, r_mid=34, thickness=28) + lower-right bowl (148, 150)
    # Wait: let's build an exact thick S-ribbon with rounded caps
    t = 28
    r_mid = 30
    r_o, r_i = r_mid + t / 2, r_mid - t / 2
    # Top loop centered at (114, 104): from 180 deg clockwise to 90 deg? Let's trace carefully:
    # From top-right (114, 104-r_mid) -> 270 to 90 deg counter-clockwise -> Wait:
    # Let's do two joined arcs: upper C (open right: 315 -> 90 CCW? No, 315 -> 90 deg is CW through 0? No, 315 to 90 CCW goes via 270 -> 180 -> 90!)
    cx1, cy1 = 122, 102
    cx2, cy2 = 122, 162  # cy2 - cy1 = 60 = 2 * r_mid -> tangent at (122, 132)!
    # Outer path of S:
    # Start at top-right tip of upper arc at angle -30 deg on upper circle
    a1 = -30
    a2 = 150
    p_s = polar(cx1, cy1, r_o, a1)
    p_si = polar(cx1, cy1, r_i, a1)
    # Upper arc goes CCW from -30 to 90 (240 deg)
    p_mid_o = (cx1, cy1 + r_o)  # Wait: at 90 deg, outer of upper is inner of lower!
    # Simpler: build S from upper circle (cx1, cy1) sweeping 270->90 CCW (top->left->mid)
    # and lower circle (cx2, cy2) sweeping 270->90 CW (mid->right->bottom)!
    # Outer radius on top is r_o, which at y=132 becomes inner radius r_i of lower!
    # Wait: if r_mid = 26, t = 26 -> r_o = 39, r_i = 13.
    # Let's verify: cy2 - cy1 = 2 * r_mid = 52!
    # At junction (cx, 132): upper outer = cy1 + r_o = 106+39 = 145; lower inner = cy2 - r_i = 158-13 = 145! EXACT!
    # Upper inner = cy1 + r_i = 106+13 = 119; lower outer = cy2 - r_o = 158-39 = 119! EXACT!
    cx = 126
    r_m = 25
    w = 24
    ro, ri = r_m + w / 2, r_m - w / 2
    cy1, cy2 = 128 - r_m, 128 + r_m
    rc = w / 2
    # Start at top-right (-25 deg on circle 1)
    p0_o = polar(cx, cy1, ro, -20)
    p0_i = polar(cx, cy1, ri, -20)
    # End at bottom-left (160 deg on circle 2)
    p1_o = polar(cx, cy2, ro, 160)
    p1_i = polar(cx, cy2, ri, 160)
    s_path = (
        f"M{n(p0_o[0])} {n(p0_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy1 + ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p1_i[0])} {n(p1_i[1])}"
        f"A{n(rc)} {n(rc)} 0 0 0 {n(p1_o[0])} {n(p1_o[1])}"
        f"A{n(ro)} {n(ro)} 0 1 0 {n(cx)} {n(cy2 - ro)}"
        f"A{n(ri)} {n(ri)} 0 0 1 {n(p0_i[0])} {n(p0_i[1])}"
        f"A{n(rc)} {n(rc)} 0 0 0 {n(p0_o[0])} {n(p0_o[1])}Z"
    )
    spark = circle_path(198, 72, 22)
    return [("a", outer), ("b", s_path), ("c", spark)]


def cand3_twin_spiral():
    """Two identical 180-deg rotated modular orbital hooks spiraling around an active central node."""
    # Each hook: outer arc (r=108..74) from 200 deg to 345 deg, then angling/curving inward to a hub
    # Let's try clean concentric 2-band orbital hooks + central core node
    # Hook A: outer arc 165 -> 335 deg (r 108..74), joined seamlessly to inner spiral or stepped leg
    cx, cy = 128, 128
    # Actually let's test two outer-to-inner spiral arcs using clean tangent arcs:
    # Outer arc R1=108..74 centered at (128,128) from 165 deg to 330 deg (165 deg sweep)
    # Then a smaller inward-curving tail centered at (128 + 38*cos(330), 128 + 38*sin(330))?
    # Let's compute exact tangent inward turn!
    # At angle theta=330 deg: outer center is (128, 128), outer radius 108, inner radius 74 (mid 91, width 34).
    # If it turns inward around a pivot at radius 56 along angle 330 deg:
    # Center of turn C2 = polar(128, 128, 56, 330). Radius of midline turn = 91 - 56 = 35!
    # Then outer edge of turn has radius 35 + 17 = 52, inner edge of turn has radius 35 - 17 = 18!
    # At 330 deg on C2: C2 + 52*u = 128 + (56+52)*u = 128 + 108*u (EXACT TANGENT!)
    # C2 + 18*u = 128 + (56+18)*u = 128 + 74*u (EXACT TANGENT!)
    # Let it turn 140 deg clockwise from 330 to 330+140=470 (110 deg) with rounded cap!
    th = 335
    r_o, r_i = 108, 74
    w = r_o - r_i
    rc = w / 2
    r_mid = (r_o + r_i) / 2  # 91
    r_piv = 55
    r_t_mid = r_mid - r_piv  # 36
    r_to, r_ti = r_t_mid + rc, r_t_mid - rc  # 53, 19
    c2 = polar(cx, cy, r_piv, th)
    th2 = th + 135  # turn inward 135 deg
    start_deg = 175
    p_s_o = polar(cx, cy, r_o, start_deg)
    p_s_i = polar(cx, cy, r_i, start_deg)
    p_j_o = polar(cx, cy, r_o, th)
    p_j_i = polar(cx, cy, r_i, th)
    p_e_o = polar(c2[0], c2[1], r_to, th2)
    p_e_i = polar(c2[0], c2[1], r_ti, th2)
    hook_a = (
        f"M{n(p_s_o[0])} {n(p_s_o[1])}"
        f"A{n(r_o)} {n(r_o)} 0 0 1 {n(p_j_o[0])} {n(p_j_o[1])}"
        f"A{n(r_to)} {n(r_to)} 0 0 1 {n(p_e_o[0])} {n(p_e_o[1])}"
        f"A{n(rc)} {n(rc)} 0 0 1 {n(p_e_i[0])} {n(p_e_i[1])}"
        f"A{n(r_ti)} {n(r_ti)} 0 0 0 {n(p_j_i[0])} {n(p_j_i[1])}"
        f"A{n(r_i)} {n(r_i)} 0 0 0 {n(p_s_i[0])} {n(p_s_i[1])}"
        f"A{n(rc)} {n(rc)} 0 0 1 {n(p_s_o[0])} {n(p_s_o[1])}Z"
    )
    # Rotate hook_a by 180 deg around (128, 128)
    p_s_o_b = polar(cx, cy, r_o, start_deg + 180)
    p_s_i_b = polar(cx, cy, r_i, start_deg + 180)
    p_j_o_b = polar(cx, cy, r_o, th + 180)
    p_j_i_b = polar(cx, cy, r_i, th + 180)
    c2_b = polar(cx, cy, r_piv, th + 180)
    p_e_o_b = polar(c2_b[0], c2_b[1], r_to, th2 + 180)
    p_e_i_b = polar(c2_b[0], c2_b[1], r_ti, th2 + 180)
    hook_b = (
        f"M{n(p_s_o_b[0])} {n(p_s_o_b[1])}"
        f"A{n(r_o)} {n(r_o)} 0 0 1 {n(p_j_o_b[0])} {n(p_j_o_b[1])}"
        f"A{n(r_to)} {n(r_to)} 0 0 1 {n(p_e_o_b[0])} {n(p_e_o_b[1])}"
        f"A{n(rc)} {n(rc)} 0 0 1 {n(p_e_i_b[0])} {n(p_e_i_b[1])}"
        f"A{n(r_ti)} {n(r_ti)} 0 0 0 {n(p_j_i_b[0])} {n(p_j_i_b[1])}"
        f"A{n(r_i)} {n(r_i)} 0 0 0 {n(p_s_i_b[0])} {n(p_s_i_b[1])}"
        f"A{n(rc)} {n(rc)} 0 0 1 {n(p_s_o_b[0])} {n(p_s_o_b[1])}Z"
    )
    core = circle_path(128, 128, 22)
    return [("a", hook_a), ("b", hook_b), ("c", core)]


def cand4_tri_orbit():
    """Three asymmetric modular arcs forming a kinetic open orbit (no center dot)."""
    # Left big C-arc (navy): 75 -> 255 (180 deg) outer embrace, R=108..72
    a = arc_band(128, 128, 108, 72, 82, 260, "round", "round")
    # Right-bottom inner sweeping bridge (cyan): R=82..48 from -20 to +105? Let's make an interlocking cycle:
    # What if b is an inner arc from 280 -> 100 at R=60..28, shifted slightly right/down?
    # Wait: let's keep concentric clean gaps!
    # Outer ring R=108..74 split into:
    # a: 80 -> 250 (170 deg, left/bottom/top-left)
    # c: 280 -> 355 (75 deg, top-right accent arc)
    # And inner ring R=60..28:
    # b: 335 -> 165 (190 deg, right/bottom-left inner sweep) -> weaves through!
    a = arc_band(128, 128, 108, 74, 85, 250, "round", "round")
    b = arc_band(128, 128, 60, 26, 330, 175, "round", "round")
    c = arc_band(128, 128, 108, 74, 275, 345, "round", "round")
    return [("a", a), ("b", b), ("c", c)]


def cand5_interlock_cycle():
    """Two offset modular C-rings interlocking diagonally (like two partners looping together) + spark."""
    # Circle 1 centered (106, 114), R=76..46, open toward bottom-right (+45 deg): sweep 72 to 360+18
    # Circle 2 centered (150, 142), R=76..46, open toward top-left (225 deg): sweep 252 to 360+198
    # Wait: let's check if they overlap or have clean gaps!
    # Distance between (106,114) and (150,142) = sqrt(44^2 + 28^2) = 52.15
    # With R_out=76, R_in=46, they interlock in the middle! We need clean gaps so it's not a tangle.
    # Instead, let's make two semi-loops that DO NOT collide:
    # Upper-left C-loop centered (118, 116), R=84..52, from 135 to 350 (215 deg)
    # Lower-right C-loop centered (138, 140), R=84..52, from 315 to 170 (215 deg)
    # Wait: check distance = sqrt(20^2 + 24^2) = 31.2 -> rings would overlap!
    # Let's put them side-by-side diagonally with gap!
    # Or concentric half-rings shifted along 45 deg!
    # Let's try: outer C-arc centered (128,128) R=108..74 (50 -> 305),
    # inner J-loop centered (142,128) R=60..28 (270 -> 140),
    # and a crisp rounded-bar or dot at (198, 74)
    a = arc_band(124, 128, 108, 74, 52, 308, "round", "round")
    b = arc_band(142, 128, 58, 26, 265, 135, "round", "round")
    c = circle_path(198, 74, 20)
    return [("a", a), ("b", b), ("c", c)]


def cand6_kinetic_turbine():
    """Three identical 120-deg modular crescent blades curving inward around an open center."""
    # Each blade is a curved teardrop/arc module: outer arc R=108 (100 deg) + inner arc curving smoothly back
    parts = []
    roles = ["a", "b", "c"]
    cx, cy = 128, 128
    for i, role in enumerate(roles):
        a0 = i * 120 - 90
        # Outer arc: radius 108 from a0 to a0 + 86
        # Inner arc: radius 66 from a0 + 86 back to a0 + 18 (tapered? Or constant width turning inward!)
        # Let's make an arc band from r_out=108, r_in=72 spanning a0 to a0+85,
        # WITH its leading head turning inward to r=42!
        th = a0 + 72
        r_o, r_i = 108, 72
        rc = (r_o - r_i) / 2  # 18
        r_piv = 56
        r_to, r_ti = (r_o + r_i) / 2 - r_piv + rc, (r_o + r_i) / 2 - r_piv - rc  # 52, 16
        c2 = polar(cx, cy, r_piv, th)
        th2 = th + 100
        p_s_o = polar(cx, cy, r_o, a0)
        p_s_i = polar(cx, cy, r_i, a0)
        p_j_o = polar(cx, cy, r_o, th)
        p_j_i = polar(cx, cy, r_i, th)
        p_e_o = polar(c2[0], c2[1], r_to, th2)
        p_e_i = polar(c2[0], c2[1], r_ti, th2)
        d = (
            f"M{n(p_s_o[0])} {n(p_s_o[1])}"
            f"A{n(r_o)} {n(r_o)} 0 0 1 {n(p_j_o[0])} {n(p_j_o[1])}"
            f"A{n(r_to)} {n(r_to)} 0 0 1 {n(p_e_o[0])} {n(p_e_o[1])}"
            f"A{n(rc)} {n(rc)} 0 0 1 {n(p_e_i[0])} {n(p_e_i[1])}"
            f"A{n(r_ti)} {n(r_ti)} 0 0 0 {n(p_j_i[0])} {n(p_j_i[1])}"
            f"A{n(r_i)} {n(r_i)} 0 0 0 {n(p_s_i[0])} {n(p_s_i[1])}"
            f"A{n(rc)} {n(rc)} 0 0 1 {n(p_s_o[0])} {n(p_s_o[1])}Z"
        )
        parts.append((role, d))
    return parts


CANDS = {
    "01-orbit-embrace": cand1_orbit_embrace,
    "02-orbit-hook": cand2_orbit_hook,
    "03-twin-spiral": cand3_twin_spiral,
    "04-tri-orbit": cand4_tri_orbit,
    "05-interlock-cycle": cand5_interlock_cycle,
    "06-kinetic-turbine": cand6_kinetic_turbine,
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
        svg_path = os.path.join(out, f"{name}-grey.svg")
        with open(svg_path, "w") as f:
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
    sheet_path = os.path.join(out, "explore-r2.png")
    sheet.save(sheet_path)
    print("saved", sheet_path)
