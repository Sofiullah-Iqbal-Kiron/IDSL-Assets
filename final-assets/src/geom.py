"""Geometry and type helpers for the IDSL logo concepts (exact arcs, fillets, outlined text)."""
import math

PREC = 2


def n(v):
    """Format a number compactly (max PREC decimals, no trailing zeros, no -0)."""
    s = f"{v:.{PREC}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def fillet_path(pts, radii):
    """Closed polygon with a circular fillet of radius radii[i] at vertex i (0 = sharp).

    Works for convex and concave corners; the arc sweep follows the turn direction.
    """
    if not isinstance(radii, (list, tuple)):
        radii = [radii] * len(pts)
    corners = []
    count = len(pts)
    for i in range(count):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % count]
        v1 = (p1[0] - p0[0], p1[1] - p0[1])
        v2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1, l2 = math.hypot(*v1), math.hypot(*v2)
        u1, u2 = (v1[0] / l1, v1[1] / l1), (v2[0] / l2, v2[1] / l2)
        cross = u1[0] * u2[1] - u1[1] * u2[0]
        dot = u1[0] * u2[0] + u1[1] * u2[1]
        turn = math.atan2(abs(cross), dot)
        r = radii[i]
        if r <= 0 or turn < 1e-9:
            corners.append(("P", p1))
            continue
        d = r * math.tan(turn / 2)
        a = (p1[0] - u1[0] * d, p1[1] - u1[1] * d)
        b = (p1[0] + u2[0] * d, p1[1] + u2[1] * d)
        corners.append(("A", a, b, r, 1 if cross > 0 else 0))
    first = corners[0]
    start = first[1] if first[0] == "P" else first[2]
    out = [f"M{n(start[0])} {n(start[1])}"]
    for c in corners[1:] + [corners[0]]:
        if c[0] == "P":
            out.append(f"L{n(c[1][0])} {n(c[1][1])}")
        else:
            _, a, b, r, sweep = c
            out.append(f"L{n(a[0])} {n(a[1])}A{n(r)} {n(r)} 0 0 {sweep} {n(b[0])} {n(b[1])}")
    out.append("Z")
    return "".join(out)


def circle_path(cx, cy, r):
    return (f"M{n(cx - r)} {n(cy)}A{n(r)} {n(r)} 0 1 1 {n(cx + r)} {n(cy)}"
            f"A{n(r)} {n(r)} 0 1 1 {n(cx - r)} {n(cy)}Z")


def rot180(pts, c=128):
    return [(2 * c - x, 2 * c - y) for x, y in pts]


def svg_doc(body, w=256, h=256, title="IDSL logo"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n(w)} {n(h)}" width="{n(w)}" '
            f'height="{n(h)}" role="img" aria-labelledby="title">\n  <title id="title">{title}</title>\n'
            f'{body}\n</svg>\n')


class Type:
    """Shape text with HarfBuzz (kerning) and outline it with fontTools at a given weight."""

    def __init__(self, font_path, wght):
        import uharfbuzz as hb
        from fontTools.ttLib import TTFont
        from fontTools.varLib.instancer import instantiateVariableFont
        self.hb = hb
        blob = hb.Blob.from_file_path(font_path)
        self.face = hb.Face(blob)
        self.font = hb.Font(self.face)
        self.font.set_variations({"wght": wght})
        self.upem = self.face.upem
        static = instantiateVariableFont(TTFont(font_path), {"wght": wght})
        self.glyphs = static.getGlyphSet()
        self.order = static.getGlyphOrder()
        os2 = static["OS/2"]
        self.cap = os2.sCapHeight
        self.xh = os2.sxHeight

    def path(self, text, size, x, y, tracking=0.0):
        """Return (svg path d, advance width) for text with its baseline at y. tracking in em."""
        from fontTools.pens.svgPathPen import SVGPathPen
        from fontTools.pens.transformPen import TransformPen
        buf = self.hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        self.hb.shape(self.font, buf, {"kern": True, "liga": True})
        s = size / self.upem
        pen = SVGPathPen(self.glyphs, ntos=n)
        cx = 0.0
        infos, positions = buf.glyph_infos, buf.glyph_positions
        for i, (info, pos) in enumerate(zip(infos, positions)):
            g = self.order[info.codepoint]
            t = TransformPen(pen, (s, 0, 0, -s, x + (cx + pos.x_offset) * s, y - pos.y_offset * s))
            self.glyphs[g].draw(t)
            cx += pos.x_advance + (tracking * self.upem if i < len(infos) - 1 else 0)
        return pen.getCommands(), cx * s
