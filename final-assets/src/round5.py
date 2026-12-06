"""Round-5 concepts for IDSL: 3 refined 'S' ('Solution') designs inside the Bevel Clasp frame.

Usage: .venv/bin/python -I logo/src/round5.py <out_dir> <font.ttf> <version>
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Type, fillet_path, n, svg_doc  # noqa: E402

BLACK = "#111111"
TONE = {"a": BLACK, "b": "#4d4d4d", "c": "#9a9a9a"}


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


def s_slanted_spark(cx=128, cy=128, r=34):
    """A: Exact 45-deg diamond outer contour with exact 15-deg forward-tilted S-cuts."""
    m = -math.tan(math.radians(15))
    cos15 = math.cos(math.radians(15))

    def hit_ur(y0):
        x = (1.0 + y0 / r) / (1.0 / r - m / r)
        return (x, y0 + m * x)

    # Slit vertical intercept gap = 9.5 / cos15 so perpendicular slit width is exact 9.5
    dy = 9.5 / cos15
    y1a = -13.0
    y1b = y1a + dy
    p1a_edge = hit_ur(y1a)
    p1b_edge = hit_ur(y1b)
    x1_in = -11.5
    p1a_in = (x1_in, y1a + m * x1_in)
    p1b_in = (x1_in, y1b + m * x1_in)

    p2a_edge = (-p1a_edge[0], -p1a_edge[1])
    p2b_edge = (-p1b_edge[0], -p1b_edge[1])
    p2a_in = (-p1a_in[0], -p1a_in[1])
    p2b_in = (-p1b_in[0], -p1b_in[1])

    pts = [
        (0, -r),
        p1a_edge, p1a_in, p1b_in, p1b_edge,
        (r, 0),
        (0, r),
        p2a_edge, p2a_in, p2b_in, p2b_edge,
        (-r, 0),
    ]
    radii = [7, 2.5, 4.6, 4.6, 2.5, 7, 7, 2.5, 4.6, 4.6, 2.5, 7]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


def s_bold_counter(cx=128, cy=128, r=34):
    """B: True 45-deg rounded diamond with wide 11-unit round-ended horizontal S-channels."""
    def x_edge(y):
        return r * (1.0 - abs(y) / r)

    y1a, y1b = -15.0, -4.0
    y2a, y2b = 4.0, 15.0
    x1, x2 = -11.0, 11.0
    pts = [
        (0, -r),
        (x_edge(y1a), y1a), (x1, y1a), (x1, y1b), (x_edge(y1b), y1b),
        (r, 0),
        (0, r),
        (-x_edge(y2b), y2b), (x2, y2b), (x2, y2a), (-x_edge(y2a), y2a),
        (-r, 0),
    ]
    radii = [8, 4, 5.4, 5.4, 4, 8, 8, 4, 5.4, 5.4, 4, 8]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


def s_faceted_monogram(cx=128, cy=128):
    """C: Open-mouthed faceted S-monogram built on exact 0/30/90-deg angles with diamond apexes."""
    # Use clean 30-deg slopes (tan 30 = 0.577) or 1:1.5 clean ratios -> let's use exact 30-deg bevels!
    # Outer width = 48 (x = +/-24), height = 68 (y = +/-34), top/bottom apex at +/-34 with 30-deg shoulders!
    # Let's snap every slant to 30 deg from horizontal (dy = dx * tan(30)):
    t30 = math.tan(math.radians(30))  # ~0.57735
    dx_outer = 24.0
    y_sh = 34.0 - dx_outer * t30  # 20.14
    dx_in = 10.0
    # Inner chevron from (0, -21) down by dx_in*t30
    y_in = 21.0 - dx_in * t30     # 15.23
    # Waist slope from (-24, -6) to (+24, +6)? No, let's check angle of (-24,-6)->(+24,+6): atan(12/48) = 14.04 -> snap to 15 deg!
    t15 = math.tan(math.radians(15))
    y_w_out = dx_outer * t15      # 6.43
    y_w_in = dx_in * t15          # 2.68 (wait: let's make inner waist at x=+/-10, y=+/-6 so vertical/slant stays clean!)
    # Even cleaner: exact 15-deg waist from (-24, -6.43) to (+24, +6.43)? No, let's check:
    # (-10, -5.5) -> (+24, +3.61) has slope 15 deg!
    # (-24, -6) -> (-24, -y_sh): vertical (90 deg)!
    pts = [
        (0, -34.0),
        (24.0, -y_sh),
        (24.0, -10.0),
        (10.0, -10.0),
        (10.0, -y_in),
        (0, -21.0),
        (-10.0, -y_in),
        (-10.0, -10.0 + 10.0 * t15),     # start 15-deg lower waist edge
        (24.0, -10.0 + 44.0 * t15),      #Wait: -10 + 11.79 = +1.79 -> let's make it drop further for thick waist!
    ]
    # Better: use 15-deg slope for BOTH edges of the diagonal waist bar!
    # Wait: top inner left corner at (-10, -14), bottom outer left corner at (-24, -7).
    # From (-10, -14) going down-right at 15 deg to x=24 -> y = -14 + 34*t15 = -4.89? Wait: too shallow; use 30 deg for waist!
    # At 30 deg: (-10, -14) -> (+24, -14 + 34*0.577) = (+24, +5.63) -> 30-deg diagonal!
    # And bottom edge of waist parallel at 30 deg: (-24, -5.63) -> (+10, +14)!
    # Let's check vertical thickness between (-10,-14)->(24,5.63) and (-24,-5.63)->(10,14):
    # At x=0: y_top = -14 + 10*t30 = -8.23, y_bot = -5.63 + 24*t30 = +8.23 -> vertical thickness = 16.46, perpendicular thickness = 16.46*cos(30) = 14.25!!
    # EXACT 30-DEG UNIFORM-THICKNESS WAIST!!
    y_waist_edge = 5.63
    pts = [
        (0, -34.0),
        (24.0, -y_sh),
        (24.0, -10.5),
        (10.0, -10.5),
        (10.0, -y_in),
        (0, -21.0),
        (-10.0, -y_in),
        (-10.0, -14.0),
        (24.0, y_waist_edge),
        (24.0, y_sh),
        (0, 34.0),
        (-24.0, y_sh),
        (-24.0, 10.5),
        (-10.0, 10.5),
        (-10.0, y_in),
        (0, 21.0),
        (10.0, y_in),
        (10.0, 14.0),
        (-24.0, -y_waist_edge),
        (-24.0, -y_sh),
    ]
    radii = [5, 5, 3, 3, 2, 3, 3, 2, 5, 5, 5, 5, 3, 3, 2, 3, 3, 2, 5, 5]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


def opt_a():
    a, b = clasp_frame()
    return [("a", a), ("b", b), ("c", s_slanted_spark())], 238


def opt_b():
    a, b = clasp_frame()
    return [("a", a), ("b", b), ("c", s_bold_counter())], 238


def opt_c():
    a, b = clasp_frame()
    return [("a", a), ("b", b), ("c", s_faceted_monogram())], 238


def body(parts, tonal, indent="  "):
    return "\n".join(f'{indent}<path id="{r}" fill="{TONE[r] if tonal else BLACK}" d="{d}"/>' for r, d in parts)


def lockup(parts, x_right, typ_hero, typ_sub, tonal=False, cap_hero=80.0, cap_sub=26.0, gap_x=42.0, gap_y=22.0):
    sz_hero = cap_hero / (typ_hero.cap / typ_hero.upem)
    sz_sub = cap_sub / (typ_sub.cap / typ_sub.upem)
    total_h = cap_hero + gap_y + cap_sub
    top = 128 - total_h / 2
    y_hero = top + cap_hero
    y_sub = y_hero + gap_y + cap_sub
    x = x_right + gap_x
    d1, w1 = typ_hero.path("IDSL", sz_hero, x, y_hero, tracking=-0.02)
    d2, w2 = typ_sub.path("Isaac Digital Solution Lab", sz_sub, x + 2, y_sub, tracking=0.01)
    w = int(math.ceil(x + max(w1, w2) + 28))
    g = (
        f'  <g id="symbol">\n{body(parts, tonal, "    ")}\n  </g>\n'
        f'  <g id="wordmark" fill="{BLACK}">\n    <path d="{d1}"/>\n    <path d="{d2}"/>\n  </g>'
    )
    return svg_doc(g, w=w, h=256, title="Isaac Digital Solution Lab (IDSL) logo")


VARIANTS = {
    "a-slanted-spark-s": opt_a,
    "b-bold-counter-s": opt_b,
    "c-faceted-mono-s": opt_c,
}

if __name__ == "__main__":
    out, font, v = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    typ_hero = Type(font, 800)
    typ_sub = Type(font, 600)
    for name, fn in VARIANTS.items():
        parts, x_right = fn()
        files = {
            "": svg_doc(body(parts, False), title=f"IDSL concept {name}"),
            "-grey": svg_doc(body(parts, True), title=f"IDSL concept {name}"),
            "-lockup": lockup(parts, x_right, typ_hero, typ_sub, tonal=False),
            "-lockup-grey": lockup(parts, x_right, typ_hero, typ_sub, tonal=True),
        }
        for suffix, doc in files.items():
            with open(os.path.join(out, f"{name}-{v}{suffix}.svg"), "w") as f:
                f.write(doc)
    print("written", len(VARIANTS) * 4, "files")
