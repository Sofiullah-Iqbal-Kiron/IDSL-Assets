"""Test 16 px small-size cut options for IDSL Orbital Swirl + Slanted Spark-S."""
import io
import math
import os
import sys

import cairosvg
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import fillet_path, n, svg_doc  # noqa: E402
from round5 import s_slanted_spark  # noqa: E402
from round6 import polar  # noqa: E402

NAVY, CYAN, ORANGE = "#0E2148", "#18A4E0", "#FF7A1C"


def swirl_hooks(r_o=108, r_i=78):
    cx, cy = 128, 128
    w = r_o - r_i
    r_piv = 60
    r_tm = (r_o + r_i) / 2 - r_piv
    r_to, r_ti = r_tm + w / 2, r_tm - w / 2
    start_deg, th, th2 = 175, 292, 404

    def hook(off):
        sd, t1, t2 = start_deg + off, th + off, th2 + off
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

    return hook(0), hook(180)


def spark_wide(cx=128, cy=128, r=36, slit=13.5):
    m = -math.tan(math.radians(15))
    cos15 = math.cos(math.radians(15))

    def hit_ur(y0):
        x = (1.0 + y0 / r) / (1.0 / r - m / r)
        return (x, y0 + m * x)

    dy = slit / cos15
    y1a = -15.5
    y1b = y1a + dy
    p1a_edge, p1b_edge = hit_ur(y1a), hit_ur(y1b)
    x1_in = -10.0
    p1a_in, p1b_in = (x1_in, y1a + m * x1_in), (x1_in, y1b + m * x1_in)
    p2a_edge, p2b_edge = (-p1a_edge[0], -p1a_edge[1]), (-p1b_edge[0], -p1b_edge[1])
    p2a_in, p2b_in = (-p1a_in[0], -p1a_in[1]), (-p1b_in[0], -p1b_in[1])
    pts = [
        (0, -r), p1a_edge, p1a_in, p1b_in, p1b_edge, (r, 0),
        (0, r), p2a_edge, p2a_in, p2b_in, p2b_edge, (-r, 0),
    ]
    radii = [7, 2.5, 5.5, 5.5, 2.5, 7, 7, 2.5, 5.5, 5.5, 2.5, 7]
    return fillet_path([(cx + x, cy + y) for x, y in pts], radii)


def spark_solid(cx=128, cy=128, r=32):
    return fillet_path([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], 8)


def render_svg(parts, px, color=True):
    fills = {"a": NAVY, "b": CYAN, "c": ORANGE} if color else {"a": "#111111", "b": "#111111", "c": "#111111"}
    body = "\n".join(f'  <path fill="{fills[r]}" d="{d}"/>' for r, d in parts)
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg_doc(body).encode(), output_width=px, output_height=px))).convert("RGBA")


a, b = swirl_hooks(108, 78)
a_b, b_b = swirl_hooks(110, 76)  # slightly thicker for tiny 16px

cases = [
    ("master (r33 slit9.5)", [("a", a), ("b", b), ("c", s_slanted_spark(r=33))]),
    ("small wide-S (r36 slit13.5)", [("a", a_b), ("b", b_b), ("c", spark_wide())]),
    ("small solid diamond (r32)", [("a", a_b), ("b", b_b), ("c", spark_solid())]),
]

sheet = Image.new("RGB", (760, 320), "#F4F4F1")
d = ImageDraw.Draw(sheet)
for i, (label, parts) in enumerate(cases):
    x = 20 + i * 245
    for row, col in ((0, True), (1, False)):
        y = 20 + row * 140
        im32 = render_svg(parts, 32, col)
        im16 = render_svg(parts, 16, col)
        im16z = im16.resize((64, 64), Image.NEAREST)
        sheet.paste(im32, (x, y), im32)
        sheet.paste(im16, (x + 48, y + 8), im16)
        sheet.paste(im16z, (x + 86, y - 10), im16z)
    d.text((x, 290), label, fill="#222222")
out = "logo/concepts/round-6/explore/test-small-16px.png"
sheet.save(out)
print("saved", out)
