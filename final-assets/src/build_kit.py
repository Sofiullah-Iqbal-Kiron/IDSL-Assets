"""Build the complete IDSL Final Logo Kit (Orbital Swirl + Slanted Spark-S).

Generates:
  - Master symbol (color, on-dark, black, optically-thinned white, mono-navy, small-16px cut, square)
  - Lockups (horizontal, horizontal-tagline, stacked, stacked-tagline, wordmark) in all colour variants
  - High-res PNGs, full web/PWA icon set (favicon.ico, PNGs, webmanifest, head snippet)
  - Social profile avatars & covers
  - Motion SVG (CSS-animated symbol)

Usage: .venv/bin/python -I final-assets/src/build_kit.py final-assets/outputs final-assets/fonts/manrope/Manrope-Variable.ttf
"""
import io
import math
import os
import subprocess
import sys

import cairosvg
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Type, fillet_path, n, svg_doc  # noqa: E402
from round5 import s_slanted_spark  # noqa: E402
from round6 import polar  # noqa: E402

NAVY = "#0E2148"
CYAN = "#18A4E0"
ORANGE = "#FF7A1C"
SLATE = "#475569"
BLACK = "#000000"
WHITE = "#FFFFFF"

PAL_LIGHT = {"a": NAVY, "b": CYAN, "c": ORANGE}
PAL_ON_DARK = {"a": WHITE, "b": CYAN, "c": ORANGE}
PAL_BLACK = {"a": BLACK, "b": BLACK, "c": BLACK}
PAL_WHITE = {"a": WHITE, "b": WHITE, "c": WHITE}
PAL_MONO = {"a": NAVY, "b": NAVY, "c": NAVY}


def swirl_hooks(r_o=108.0, r_i=78.0):
    cx, cy = 128.0, 128.0
    w = r_o - r_i
    r_piv = 60.0
    r_tm = (r_o + r_i) / 2.0 - r_piv
    r_to, r_ti = r_tm + w / 2.0, r_tm - w / 2.0
    start_deg, th, th2 = 175.0, 292.0, 404.0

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


def symbol_parts(thinned=False, small=False):
    if small:
        a, b = swirl_hooks(110.0, 76.0)
        c = fillet_path([(128, 96), (160, 128), (128, 160), (96, 128)], 8)
        return [("a", a), ("b", b), ("c", c)]
    if thinned:
        # ~3.5% stroke thinning for white-on-dark irradiation compensation
        a, b = swirl_hooks(107.4, 78.6)
        c = s_slanted_spark(128, 128, r=32.2)
        return [("a", a), ("b", b), ("c", c)]
    a, b = swirl_hooks(108.0, 78.0)
    c = s_slanted_spark(128, 128, r=33.0)
    return [("a", a), ("b", b), ("c", c)]


def render_paths(parts, pal, indent="  "):
    return "\n".join(f'{indent}<path id="{r}" fill="{pal[r]}" d="{d}"/>' for r, d in parts)


def text_ink_bounds(typ, text, size, tracking=0.0):
    """Return (xmin, ymin, xmax, ymax) of shaped text drawn at origin (0, 0)."""
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.pens.transformPen import TransformPen

    buf = typ.hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    typ.hb.shape(typ.font, buf, {"kern": True, "liga": True})
    s = size / typ.upem
    bp = BoundsPen(typ.glyphs)
    cx = 0.0
    infos, positions = buf.glyph_infos, buf.glyph_positions
    for i, (info, pos) in enumerate(zip(infos, positions)):
        g = typ.order[info.codepoint]
        t = TransformPen(bp, (s, 0, 0, -s, (cx + pos.x_offset) * s, -pos.y_offset * s))
        typ.glyphs[g].draw(t)
        cx += pos.x_advance + (tracking * typ.upem if i < len(infos) - 1 else 0)
    return bp.bounds  # (xmin, ymin, xmax, ymax)


def centered_text_path(typ, text, size, cx_target, y_baseline, tracking=0.0):
    xmin, _, xmax, _ = text_ink_bounds(typ, text, size, tracking)
    x_draw = cx_target - (xmin + xmax) / 2.0
    d, _ = typ.path(text, size, x_draw, y_baseline, tracking=tracking)
    return d, (xmax - xmin)


def left_aligned_text_path(typ, text, size, x_left, y_baseline, tracking=0.0):
    xmin, _, xmax, _ = text_ink_bounds(typ, text, size, tracking)
    x_draw = x_left - xmin
    d, _ = typ.path(text, size, x_draw, y_baseline, tracking=tracking)
    return d, (xmax - xmin)


def build_horizontal(typ_h, typ_s, typ_t, pal_sym, fill_hero, fill_sub, fill_tag=None, with_tagline=False, thinned=False):
    parts = symbol_parts(thinned=thinned)
    x_text = 236 + 44
    if with_tagline:
        cap_h, cap_s, cap_t = 74.0, 24.0, 17.5
        gap_hs, gap_st = 18.0, 16.0
        total_h = cap_h + gap_hs + cap_s + gap_st + cap_t
        top = 128.0 - total_h / 2.0
        y_h = top + cap_h
        y_s = y_h + gap_hs + cap_s
        y_t = y_s + gap_st + cap_t
        sz_h = cap_h / (typ_h.cap / typ_h.upem)
        sz_s = cap_s / (typ_s.cap / typ_s.upem)
        sz_t = cap_t / (typ_t.cap / typ_t.upem)
        d1, w1 = left_aligned_text_path(typ_h, "IDSL", sz_h, x_text, y_h, -0.02)
        d2, w2 = left_aligned_text_path(typ_s, "Isaac Digital Solution Lab", sz_s, x_text + 2, y_s, 0.01)
        d3, w3 = left_aligned_text_path(typ_t, "let's fix your issues together", sz_t, x_text + 2, y_t, 0.015)
        w = int(math.ceil(x_text + max(w1, w2 + 2, w3 + 2) + 28))
        g = (
            f'  <g id="symbol">\n{render_paths(parts, pal_sym, "    ")}\n  </g>\n'
            f'  <g id="wordmark">\n'
            f'    <path fill="{fill_hero}" d="{d1}"/>\n'
            f'    <path fill="{fill_sub}" d="{d2}"/>\n'
            f'    <path fill="{fill_tag}" d="{d3}"/>\n'
            f'  </g>'
        )
    else:
        cap_h, cap_s = 82.0, 26.0
        gap_hs = 22.0
        total_h = cap_h + gap_hs + cap_s
        top = 128.0 - total_h / 2.0
        y_h = top + cap_h
        y_s = y_h + gap_hs + cap_s
        sz_h = cap_h / (typ_h.cap / typ_h.upem)
        sz_s = cap_s / (typ_s.cap / typ_s.upem)
        d1, w1 = left_aligned_text_path(typ_h, "IDSL", sz_h, x_text, y_h, -0.02)
        d2, w2 = left_aligned_text_path(typ_s, "Isaac Digital Solution Lab", sz_s, x_text + 2, y_s, 0.01)
        w = int(math.ceil(x_text + max(w1, w2 + 2) + 28))
        g = (
            f'  <g id="symbol">\n{render_paths(parts, pal_sym, "    ")}\n  </g>\n'
            f'  <g id="wordmark">\n'
            f'    <path fill="{fill_hero}" d="{d1}"/>\n'
            f'    <path fill="{fill_sub}" d="{d2}"/>\n'
            f'  </g>'
        )
    return svg_doc(g, w=w, h=256, title="Isaac Digital Solution Lab (IDSL) logo")


def build_stacked(typ_h, typ_s, typ_t, pal_sym, fill_hero, fill_sub, fill_tag=None, with_tagline=False, thinned=False):
    parts = symbol_parts(thinned=thinned)
    W = 440
    cx = W / 2.0
    sym_scale = 0.84
    sym_y = 20.0
    sym_bottom = sym_y + 236.0 * sym_scale  # visual bottom of symbol
    cap_h, cap_s = 68.0, 22.5
    sz_h = cap_h / (typ_h.cap / typ_h.upem)
    sz_s = cap_s / (typ_s.cap / typ_s.upem)
    y_h = sym_bottom + 24.0 + cap_h
    y_s = y_h + 18.0 + cap_s
    d1, _ = centered_text_path(typ_h, "IDSL", sz_h, cx, y_h, -0.02)
    d2, _ = centered_text_path(typ_s, "Isaac Digital Solution Lab", sz_s, cx, y_s, 0.01)
    sym_tx = cx - 128.0 * sym_scale
    sym_ty = sym_y - 20.0 * sym_scale
    if with_tagline:
        cap_t = 16.5
        sz_t = cap_t / (typ_t.cap / typ_t.upem)
        y_t = y_s + 16.0 + cap_t
        d3, _ = centered_text_path(typ_t, "let's fix your issues together", sz_t, cx, y_t, 0.015)
        H = int(math.ceil(y_t + 30))
        tag_el = f'\n    <path fill="{fill_tag}" d="{d3}"/>'
    else:
        H = int(math.ceil(y_s + 30))
        tag_el = ""
    g = (
        f'  <g id="symbol" transform="translate({n(sym_tx)} {n(sym_ty)}) scale({sym_scale})">\n'
        f'{render_paths(parts, pal_sym, "    ")}\n  </g>\n'
        f'  <g id="wordmark">\n'
        f'    <path fill="{fill_hero}" d="{d1}"/>\n'
        f'    <path fill="{fill_sub}" d="{d2}"/>{tag_el}\n'
        f'  </g>'
    )
    return svg_doc(g, w=W, h=H, title="Isaac Digital Solution Lab (IDSL) stacked logo")


def build_wordmark(typ_h, typ_s, fill_hero, fill_sub):
    cap_h, cap_s = 82.0, 26.0
    gap_hs = 22.0
    sz_h = cap_h / (typ_h.cap / typ_h.upem)
    sz_s = cap_s / (typ_s.cap / typ_s.upem)
    pad_x, pad_y = 24.0, 24.0
    y_h = pad_y + cap_h
    y_s = y_h + gap_hs + cap_s
    d1, w1 = left_aligned_text_path(typ_h, "IDSL", sz_h, pad_x, y_h, -0.02)
    d2, w2 = left_aligned_text_path(typ_s, "Isaac Digital Solution Lab", sz_s, pad_x + 2, y_s, 0.01)
    W = int(math.ceil(pad_x + max(w1, w2 + 2) + pad_x))
    H = int(math.ceil(y_s + pad_y + 6))
    g = (
        f'  <g id="wordmark">\n'
        f'    <path fill="{fill_hero}" d="{d1}"/>\n'
        f'    <path fill="{fill_sub}" d="{d2}"/>\n'
        f'  </g>'
    )
    return svg_doc(g, w=W, h=H, title="Isaac Digital Solution Lab (IDSL) wordmark")


def build_motion_svg():
    parts = symbol_parts(thinned=False)
    # Subtle CSS animation: orbital hooks smoothly settle/breathe, spark pulses cleanly; prefers-reduced-motion respected
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-labelledby="title">
  <title id="title">Isaac Digital Solution Lab (IDSL) animated symbol</title>
  <style>
    .hook-a, .hook-b {{ transform-origin: 128px 128px; animation: idsl-orbit 6s cubic-bezier(.4,0,.2,1) infinite; }}
    .spark-s {{ transform-origin: 128px 128px; animation: idsl-spark 3s ease-in-out infinite; }}
    @keyframes idsl-orbit {{
      0%, 100% {{ transform: rotate(0deg); }}
      40% {{ transform: rotate(12deg); }}
      65% {{ transform: rotate(12deg); }}
    }}
    @keyframes idsl-spark {{
      0%, 100% {{ transform: scale(1); }}
      50% {{ transform: scale(1.06); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .hook-a, .hook-b, .spark-s {{ animation: none; }}
    }}
  </style>
  <g id="symbol">
    <path class="hook-a" fill="{NAVY}" d="{parts[0][1]}"/>
    <path class="hook-b" fill="{CYAN}" d="{parts[1][1]}"/>
    <path class="spark-s" fill="{ORANGE}" d="{parts[2][1]}"/>
  </g>
</svg>
'''


def save_svg_and_pngs(path, svg_str, widths):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg_str)
    base = os.path.splitext(path)[0]
    for w in widths:
        out_png = f"{base}-{w}.png"
        cairosvg.svg2png(bytestring=svg_str.encode("utf-8"), write_to=out_png, output_width=w)


def build_social_assets(out_dir, typ_h, typ_s, typ_t):
    os.makedirs(out_dir, exist_ok=True)
    parts_l = symbol_parts(thinned=False)
    parts_d = symbol_parts(thinned=True)

    # Avatars 1024x1024 (circle-safe ~64% scale inside square)
    for tag, bg, pal, parts in (
        ("avatar-light-1024.png", WHITE, PAL_LIGHT, parts_l),
        ("avatar-navy-1024.png", NAVY, PAL_ON_DARK, parts_d),
    ):
        svg_av = svg_doc(
            f'  <rect width="256" height="256" fill="{bg}"/>\n'
            f'  <g transform="translate(128 128) scale(0.64) translate(-128 -128)">\n'
            f'{render_paths(parts, pal, "    ")}\n  </g>',
            title=f"IDSL social avatar ({tag})",
        )
        cairosvg.svg2png(bytestring=svg_av.encode("utf-8"), write_to=os.path.join(out_dir, tag), output_width=1024, output_height=1024)

    # LinkedIn banner 1584x396 and Facebook cover 1640x924
    # Subtle geometric orbital arc background motif on Deep Navy
    horiz_dark = build_horizontal(typ_h, typ_s, typ_t, PAL_ON_DARK, WHITE, WHITE, CYAN, with_tagline=True, thinned=True)
    # Extract inner <g> content of horiz_dark
    inner_h = horiz_dark.split('<g id="symbol">', 1)[1].rsplit("</svg>", 1)[0]
    inner_h = '<g id="symbol">' + inner_h

    for name, W, H, scale, cy_off in (
        ("cover-linkedin-1584x396.png", 1584, 396, 0.85, 0),
        ("cover-facebook-1640x924.png", 1640, 924, 1.35, 0),
    ):
        # Measure horizontal width from viewBox
        vb_w = float(horiz_dark.split('viewBox="0 0 ')[1].split('"')[0].split()[0])
        tx = (W - vb_w * scale) / 2.0
        ty = (H - 256.0 * scale) / 2.0 + cy_off
        bg_rings = (
            f'  <circle cx="{-W * 0.04}" cy="{H * 1.05}" r="{H * 0.65}" fill="none" stroke="#18A4E0" stroke-opacity="0.09" stroke-width="28"/>\n'
            f'  <circle cx="{W * 1.04}" cy="{-H * 0.05}" r="{H * 0.60}" fill="none" stroke="#FF7A1C" stroke-opacity="0.08" stroke-width="24"/>\n'
        )
        banner_svg = svg_doc(
            f'  <rect width="{W}" height="{H}" fill="{NAVY}"/>\n'
            f'{bg_rings}'
            f'  <g transform="translate({n(tx)} {n(ty)}) scale({scale})">\n{inner_h}\n  </g>',
            w=W,
            h=H,
            title=f"IDSL cover {name}",
        )
        cairosvg.svg2png(bytestring=banner_svg.encode("utf-8"), write_to=os.path.join(out_dir, name), output_width=W, output_height=H)


def main():
    kit_dir = sys.argv[1]
    font_path = sys.argv[2]
    digital_dir = os.path.join(kit_dir, "digital")
    web_dir = os.path.join(kit_dir, "web")
    social_dir = os.path.join(kit_dir, "social")
    motion_dir = os.path.join(kit_dir, "motion")
    os.makedirs(digital_dir, exist_ok=True)
    os.makedirs(web_dir, exist_ok=True)
    os.makedirs(social_dir, exist_ok=True)
    os.makedirs(motion_dir, exist_ok=True)

    typ_h = Type(font_path, 800)
    typ_s = Type(font_path, 600)
    typ_t = Type(font_path, 500)

    # 1. Symbols
    sym_color = svg_doc(render_paths(symbol_parts(), PAL_LIGHT), title="IDSL symbol (full colour)")
    sym_on_dark = svg_doc(render_paths(symbol_parts(thinned=True), PAL_ON_DARK), title="IDSL symbol (on navy)")
    sym_black = svg_doc(render_paths(symbol_parts(), PAL_BLACK), title="IDSL symbol (black)")
    sym_white = svg_doc(render_paths(symbol_parts(thinned=True), PAL_WHITE), title="IDSL symbol (white)")
    sym_mono = svg_doc(render_paths(symbol_parts(), PAL_MONO), title="IDSL symbol (navy mono)")
    sym_small = svg_doc(render_paths(symbol_parts(small=True), PAL_LIGHT), title="IDSL symbol (16 px small cut)")

    save_svg_and_pngs(os.path.join(digital_dir, "idsl-symbol-color.svg"), sym_color, [512, 1024, 2048])
    save_svg_and_pngs(os.path.join(digital_dir, "idsl-symbol-on-dark.svg"), sym_on_dark, [512, 1024])
    save_svg_and_pngs(os.path.join(digital_dir, "idsl-symbol-black.svg"), sym_black, [512, 1024])
    save_svg_and_pngs(os.path.join(digital_dir, "idsl-symbol-white.svg"), sym_white, [512, 1024])
    save_svg_and_pngs(os.path.join(digital_dir, "idsl-symbol-mono-navy.svg"), sym_mono, [512, 1024])
    save_svg_and_pngs(os.path.join(digital_dir, "idsl-symbol-small.svg"), sym_small, [16, 24, 32])

    # 2. Horizontal lockups
    for suffix, pal, fh, fs, ft, thin, pngs in (
        ("color", PAL_LIGHT, NAVY, NAVY, SLATE, False, [1200, 2400]),
        ("on-dark", PAL_ON_DARK, WHITE, WHITE, CYAN, True, [1200, 2400]),
        ("black", PAL_BLACK, BLACK, BLACK, BLACK, False, [1200]),
        ("white", PAL_WHITE, WHITE, WHITE, WHITE, True, [1200]),
        ("mono-navy", PAL_MONO, NAVY, NAVY, NAVY, False, [1200]),
    ):
        h_svg = build_horizontal(typ_h, typ_s, typ_t, pal, fh, fs, with_tagline=False, thinned=thin)
        ht_svg = build_horizontal(typ_h, typ_s, typ_t, pal, fh, fs, ft, with_tagline=True, thinned=thin)
        save_svg_and_pngs(os.path.join(digital_dir, f"idsl-horizontal-{suffix}.svg"), h_svg, pngs)
        save_svg_and_pngs(os.path.join(digital_dir, f"idsl-horizontal-tagline-{suffix}.svg"), ht_svg, pngs)

    # 3. Stacked lockups
    for suffix, pal, fh, fs, ft, thin, pngs in (
        ("color", PAL_LIGHT, NAVY, NAVY, SLATE, False, [1000, 2000]),
        ("on-dark", PAL_ON_DARK, WHITE, WHITE, CYAN, True, [1000, 2000]),
        ("black", PAL_BLACK, BLACK, BLACK, BLACK, False, [1000]),
        ("white", PAL_WHITE, WHITE, WHITE, WHITE, True, [1000]),
    ):
        s_svg = build_stacked(typ_h, typ_s, typ_t, pal, fh, fs, with_tagline=False, thinned=thin)
        st_svg = build_stacked(typ_h, typ_s, typ_t, pal, fh, fs, ft, with_tagline=True, thinned=thin)
        save_svg_and_pngs(os.path.join(digital_dir, f"idsl-stacked-{suffix}.svg"), s_svg, pngs)
        save_svg_and_pngs(os.path.join(digital_dir, f"idsl-stacked-tagline-{suffix}.svg"), st_svg, pngs)

    # 4. Wordmark-only
    for suffix, fh, fs in (
        ("color", NAVY, NAVY),
        ("on-dark", WHITE, CYAN),
        ("black", BLACK, BLACK),
        ("white", WHITE, WHITE),
    ):
        wm_svg = build_wordmark(typ_h, typ_s, fh, fs)
        save_svg_and_pngs(os.path.join(digital_dir, f"idsl-wordmark-{suffix}.svg"), wm_svg, [1200])

    # 5. Web & app icon set via export_variants.py (using 3-colour on-dark artwork for app tiles!)
    skill_export = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.agents/skills/logo-design/scripts/export_variants.py")
    subprocess.run(
        [
            sys.executable, skill_export,
            os.path.join(digital_dir, "idsl-symbol-on-dark.svg"),
            "--out-dir", web_dir,
            "--name", "idsl",
            "--title", "Isaac Digital Solution Lab (IDSL)",
            "--icon-bg", NAVY,
            "--icon-fg", "keep",
            "--icon-scale", "0.68",
            "--only", "app-icon", "square", "favicon",
            "--web-icons",
        ],
        check=True,
    )
    # Overwrite favicon-16.png, favicon-32.png, and rebuild favicon.ico using idsl-symbol-small.svg at 16 & 32 px!
    small_16 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=sym_small.encode("utf-8"), output_width=16, output_height=16))).convert("RGBA")
    small_32 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=sym_small.encode("utf-8"), output_width=32, output_height=32))).convert("RGBA")
    full_48 = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=sym_color.encode("utf-8"), output_width=48, output_height=48))).convert("RGBA")
    small_16.save(os.path.join(web_dir, "favicon-16.png"))
    small_32.save(os.path.join(web_dir, "favicon-32.png"))
    small_16.save(os.path.join(web_dir, "favicon.ico"), format="ICO", append_images=[small_32, full_48])
    # Also save clean favicon.svg + idsl-favicon.svg (full-colour master) + idsl-favicon-small.svg
    with open(os.path.join(web_dir, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(sym_color)
    with open(os.path.join(web_dir, "idsl-favicon.svg"), "w", encoding="utf-8") as f:
        f.write(sym_color)
    with open(os.path.join(web_dir, "idsl-favicon-small.svg"), "w", encoding="utf-8") as f:
        f.write(sym_small)
    # Also save 1024 PNG of idsl-symbol-square & idsl-app-icon
    with open(os.path.join(web_dir, "idsl-app-icon.svg"), encoding="utf-8") as f:
        app_svg = f.read()
    cairosvg.svg2png(bytestring=app_svg.encode("utf-8"), write_to=os.path.join(web_dir, "idsl-app-icon-1024.png"), output_width=1024, output_height=1024)

    # 6. Social & Motion
    build_social_assets(social_dir, typ_h, typ_s, typ_t)
    with open(os.path.join(motion_dir, "idsl-symbol-motion.svg"), "w", encoding="utf-8") as f:
        f.write(build_motion_svg())

    print("Full IDSL logo kit built in", kit_dir)


if __name__ == "__main__":
    main()
