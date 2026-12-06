"""Provisional 3-colour preview for top Round 3 A & C directions."""
import io
import os
import sys

import cairosvg
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round3 import a1_orbit_cycle, c1_orbital_swirl, c3_clasped_clutch, c4_kinetic_bridge  # noqa: E402
from geom import svg_doc  # noqa: E402

NAVY, CYAN_SKY, ORANGE = "#0E2148", "#18A4E0", "#FF7A1C"


def sym(fn, fills, bg=None, tile=False):
    parts, _ = fn()
    body = ""
    if bg and tile:
        body += f'  <rect width="256" height="256" rx="58" fill="{bg}"/>\n'
        body += '  <g transform="translate(128 128) scale(0.68) translate(-128 -128)">\n'
    elif bg:
        body += f'  <rect width="256" height="256" fill="{bg}"/>\n  <g>\n'
    else:
        body += "  <g>\n"
    body += "\n".join(f'    <path fill="{fills[r]}" d="{d}"/>' for r, d in parts) + "\n  </g>"
    return svg_doc(body, title="IDSL Round 3 colour hint")


def png(svg, px):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px))).convert("RGBA")


if __name__ == "__main__":
    out = sys.argv[1]
    rows = [
        ("A · Orbit Cycle", a1_orbit_cycle),
        ("C · Orbital Swirl", c1_orbital_swirl),
        ("E · Clasped Clutch", c3_clasped_clutch),
        ("F · Kinetic Bridge", c4_kinetic_bridge),
    ]
    W, P = 200, 22
    sheet = Image.new("RGB", (len(rows) * (W + P) + P + 260, 2 * W + 3 * P + 50), "#F4F4F1")
    d = ImageDraw.Draw(sheet)
    for i, (label, fn) in enumerate(rows):
        x = P + i * (W + P)
        im_w = png(sym(fn, {"a": NAVY, "b": CYAN_SKY, "c": ORANGE}), W)
        im_d = png(sym(fn, {"a": "#FFFFFF", "b": CYAN_SKY, "c": ORANGE}, bg=NAVY, tile=True), W)
        sheet.paste(im_w, (x, P), im_w)
        sheet.paste(im_d, (x, 2 * P + W + 24), im_d)
        d.text((x, P + W + 6), f"{label} (light)", fill="#222222")
        d.text((x, 2 * P + 2 * W + 30), f"{label} (app icon)", fill="#222222")

    px = P + len(rows) * (W + P)
    for j, (c, name) in enumerate(((NAVY, "deep navy"), (CYAN_SKY, "cyan-sky"), (ORANGE, "warm orange"))):
        y = P + j * 74
        d.rectangle([px, y, px + 52, y + 52], fill=c)
        d.text((px + 64, y + 16), f"{name}  {c}", fill="#222222")
    d.text((px, P + 230), "provisional 3-colour palette", fill="#777777")
    sheet.save(out)
    print(out, sheet.size)
