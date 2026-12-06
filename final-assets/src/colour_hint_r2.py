"""Provisional 3-colour hint for Round 2 recommended concept (A Orbit Cycle)."""
import io
import os
import sys

import cairosvg
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from round2 import orbit_cycle  # noqa: E402
from geom import svg_doc  # noqa: E402

NAVY, CYAN_SKY, ORANGE = "#0E2148", "#18A4E0", "#FF7A1C"


def sym(fills, bg=None, tile=False):
    parts, _ = orbit_cycle()
    body = ""
    if bg and tile:
        body += f'  <rect width="256" height="256" rx="58" fill="{bg}"/>\n'
        body += '  <g transform="translate(128 128) scale(0.68) translate(-128 -128)">\n'
    elif bg:
        body += f'  <rect width="256" height="256" fill="{bg}"/>\n  <g>\n'
    else:
        body += "  <g>\n"
    body += "\n".join(f'    <path fill="{fills[r]}" d="{d}"/>' for r, d in parts) + "\n  </g>"
    return svg_doc(body, title="IDSL Orbit Cycle colour hint")


def png(svg, px):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px))).convert("RGBA")


if __name__ == "__main__":
    out = sys.argv[1]
    tiles = [
        (sym({"a": NAVY, "b": CYAN_SKY, "c": ORANGE}), "on white"),
        (sym({"a": "#FFFFFF", "b": CYAN_SKY, "c": ORANGE}, bg=NAVY), "on navy"),
        (sym({"a": "#FFFFFF", "b": CYAN_SKY, "c": ORANGE}, bg=NAVY, tile=True), "app icon"),
    ]
    W, P = 240, 24
    sheet = Image.new("RGB", (len(tiles) * (W + P) + P + 310, W + 2 * P + 40), "#F4F4F1")
    d = ImageDraw.Draw(sheet)
    for i, (svg, label) in enumerate(tiles):
        im = png(svg, W)
        x = P + i * (W + P)
        sheet.paste(im, (x, P), im)
        d.text((x, P + W + 10), label, fill="#333333")
    x = P + len(tiles) * (W + P)
    for j, (c, name) in enumerate(((NAVY, "deep navy"), (CYAN_SKY, "cyan-sky"), (ORANGE, "warm orange"))):
        y = P + j * 70
        d.rectangle([x, y, x + 52, y + 52], fill=c)
        d.text((x + 66, y + 14), f"{name}  {c}", fill="#333333")
    d.text((x, P + W + 10), "provisional 3-colour palette", fill="#777777")
    sheet.save(out)
    print(out, sheet.size)
