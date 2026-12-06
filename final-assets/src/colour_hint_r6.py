"""Provisional 3-colour preview for Round 6 wrapper variants around Slanted Spark-S."""
import io
import os
import sys

import cairosvg
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round6 import (  # noqa: E402
    a_tight_bevel, b_orbital_swirl, c_comet_orbit,
    d_asym_embrace, e_diagonal_comet, f_woven_orbit,
)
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
    return svg_doc(body, title="IDSL Round 6 colour hint")


def png(svg, px):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px))).convert("RGBA")


if __name__ == "__main__":
    out = sys.argv[1]
    rows = [
        ("A · Tight Bevel", a_tight_bevel),
        ("B · Orbital Swirl", b_orbital_swirl),
        ("C · Comet Orbit", c_comet_orbit),
        ("D · Asym Embrace", d_asym_embrace),
        ("E · Diagonal Wing", e_diagonal_comet),
        ("F · Woven Orbit", f_woven_orbit),
    ]
    W, P = 180, 20
    sheet = Image.new("RGB", (len(rows) * (W + P) + P + 240, 2 * W + 3 * P + 50), "#F4F4F1")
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
        y = P + j * 70
        d.rectangle([px, y, px + 48, y + 48], fill=c)
        d.text((px + 60, y + 14), f"{name}  {c}", fill="#222222")
    d.text((px, P + 225), "provisional 3-colour palette", fill="#777777")
    sheet.save(out)
    print(out, sheet.size)
