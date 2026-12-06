"""Generate IDSL Design System: Light & Dark tokens (JSON, CSS, Tailwind v3/v4), palette cards, and brand SVG patterns."""
from __future__ import annotations

import json
from pathlib import Path

from common import (
    BRAND_KIT,
    contrast_ratio,
    font_face_css,
    load_config,
    render_html_to_png,
    svg_data_uri,
    wcag_badge,
)


def build_design_system() -> list[Path]:
    cfg = load_config()
    out = BRAND_KIT / "design-system"
    pat_dir = out / "patterns"
    pat_dir.mkdir(parents=True, exist_ok=True)
    generated: list[Path] = []

    pal = cfg["palette"]
    core = pal["core"]
    light = pal["light"]
    dark = pal["dark"]
    sem = pal["semantic"]

    # 1. W3C Design Tokens JSON
    tokens_json = {
        "$schema": "https://design-tokens.github.io/community-group/format/",
        "brand": {
            "name": {"$value": cfg["brand"]["fullName"], "$type": "string"},
            "shortName": {"$value": cfg["brand"]["shortName"], "$type": "string"},
            "tagline": {"$value": cfg["brand"]["tagline"], "$type": "string"},
        },
        "color": {
            "core": {
                "deepNavy": {"$value": core["deepNavy"]["hex"], "$type": "color", "$description": core["deepNavy"]["role"]},
                "cyanSky": {"$value": core["cyanSky"]["hex"], "$type": "color", "$description": core["cyanSky"]["role"]},
                "warmOrange": {"$value": core["warmOrange"]["hex"], "$type": "color", "$description": core["warmOrange"]["role"]},
                "coolSlate": {"$value": core["coolSlate"]["hex"], "$type": "color", "$description": core["coolSlate"]["role"]},
            },
            "modes": {
                "light": {
                    "bgCanvas": {"$value": light["bgCanvas"], "$type": "color"},
                    "bgSubtle": {"$value": light["bgSubtle"], "$type": "color"},
                    "bgElevated": {"$value": light["bgElevated"], "$type": "color"},
                    "border": {"$value": light["border"], "$type": "color"},
                    "textPrimary": {"$value": light["textPrimary"], "$type": "color"},
                    "textSecondary": {"$value": light["textSecondary"], "$type": "color"},
                    "textMuted": {"$value": light["textMuted"], "$type": "color"},
                    "accentCyanText": {"$value": light["accentCyanText"], "$type": "color"},
                    "accentOrangeText": {"$value": light["accentOrangeText"], "$type": "color"},
                    "success": {"$value": sem["success"]["light"], "$type": "color"},
                    "warning": {"$value": sem["warning"]["light"], "$type": "color"},
                    "danger": {"$value": sem["danger"]["light"], "$type": "color"},
                    "info": {"$value": sem["info"]["light"], "$type": "color"},
                },
                "dark": {
                    "bgCanvas": {"$value": dark["bgCanvas"], "$type": "color"},
                    "bgSurface": {"$value": dark["bgSurface"], "$type": "color"},
                    "bgElevated": {"$value": dark["bgElevated"], "$type": "color"},
                    "border": {"$value": dark["border"], "$type": "color"},
                    "textPrimary": {"$value": dark["textPrimary"], "$type": "color"},
                    "textSecondary": {"$value": dark["textSecondary"], "$type": "color"},
                    "textMuted": {"$value": dark["textMuted"], "$type": "color"},
                    "accentCyanText": {"$value": dark["accentCyanText"], "$type": "color"},
                    "accentOrangeText": {"$value": dark["accentOrangeText"], "$type": "color"},
                    "success": {"$value": sem["success"]["dark"], "$type": "color"},
                    "warning": {"$value": sem["warning"]["dark"], "$type": "color"},
                    "danger": {"$value": sem["danger"]["dark"], "$type": "color"},
                    "info": {"$value": sem["info"]["dark"], "$type": "color"},
                },
            },
        },
        "typography": {
            "fontFamily": {
                "sans": {"$value": cfg["typography"]["fallbackStack"], "$type": "fontFamily"},
                "mono": {"$value": cfg["typography"]["monoStack"], "$type": "fontFamily"},
                "bangla": {"$value": cfg["typography"]["banglaStack"], "$type": "fontFamily"},
            },
            "scale": {
                "display": {"$value": "3.5rem", "$type": "dimension"},
                "h1": {"$value": "2.5rem", "$type": "dimension"},
                "h2": {"$value": "1.875rem", "$type": "dimension"},
                "h3": {"$value": "1.375rem", "$type": "dimension"},
                "bodyLg": {"$value": "1.125rem", "$type": "dimension"},
                "body": {"$value": "1rem", "$type": "dimension"},
                "caption": {"$value": "0.875rem", "$type": "dimension"},
                "micro": {"$value": "0.75rem", "$type": "dimension"},
            },
        },
        "radius": {
            "sm": {"$value": "6px", "$type": "dimension"},
            "md": {"$value": "12px", "$type": "dimension"},
            "lg": {"$value": "18px", "$type": "dimension"},
            "xl": {"$value": "24px", "$type": "dimension"},
            "pill": {"$value": "9999px", "$type": "dimension"},
        },
        "motion": {
            "easingStandard": {"$value": "cubic-bezier(0.22, 1, 0.36, 1)", "$type": "cubicBezier"},
            "easingOrbit": {"$value": "cubic-bezier(0.45, 0, 0.25, 1)", "$type": "cubicBezier"},
            "durationFast": {"$value": "180ms", "$type": "duration"},
            "durationNormal": {"$value": "320ms", "$type": "duration"},
            "durationSlow": {"$value": "640ms", "$type": "duration"},
        },
    }
    p_json = out / "tokens.json"
    p_json.write_text(json.dumps(tokens_json, indent=2) + "\n", encoding="utf-8")
    generated.append(p_json)

    # 2. CSS Custom Properties (Light default + System Dark + [data-theme="dark"] override)
    tokens_css = f"""/* ==========================================================================
   Isaac Digital Solution Lab (IDSL) — Brand Design Tokens (Light & Dark)
   ========================================================================== */

:root {{
  /* Core Brand Palette */
  --idsl-navy: {core['deepNavy']['hex']};
  --idsl-cyan: {core['cyanSky']['hex']};
  --idsl-orange: {core['warmOrange']['hex']};
  --idsl-slate: {core['coolSlate']['hex']};

  /* Light Mode Semantic Surfaces & Text (Default) */
  --idsl-bg: {light['bgCanvas']};
  --idsl-bg-subtle: {light['bgSubtle']};
  --idsl-bg-elevated: {light['bgElevated']};
  --idsl-border: {light['border']};
  --idsl-text: {light['textPrimary']};
  --idsl-text-secondary: {light['textSecondary']};
  --idsl-text-muted: {light['textMuted']};
  --idsl-accent-cyan-text: {light['accentCyanText']};
  --idsl-accent-orange-text: {light['accentOrangeText']};

  /* Status Colors (Light) */
  --idsl-success: {sem['success']['light']};
  --idsl-warning: {sem['warning']['light']};
  --idsl-danger: {sem['danger']['light']};
  --idsl-info: {sem['info']['light']};

  /* Elevation & Shadows */
  --idsl-shadow-sm: 0 2px 8px rgba(14, 33, 72, 0.06);
  --idsl-shadow-md: 0 10px 28px rgba(14, 33, 72, 0.09);
  --idsl-shadow-lg: 0 20px 48px rgba(14, 33, 72, 0.14);

  /* Typography */
  --idsl-font-sans: {cfg['typography']['fallbackStack']};
  --idsl-font-mono: {cfg['typography']['monoStack']};
  --idsl-font-bangla: {cfg['typography']['banglaStack']};

  /* Radii & Motion */
  --idsl-radius-sm: 6px;
  --idsl-radius-md: 12px;
  --idsl-radius-lg: 18px;
  --idsl-radius-xl: 24px;
  --idsl-radius-pill: 9999px;
  --idsl-ease: cubic-bezier(0.22, 1, 0.36, 1);
  --idsl-duration-fast: 180ms;
  --idsl-duration-normal: 320ms;
  --idsl-duration-slow: 640ms;
  color-scheme: light;
}}

/* Automatic OS Dark Mode */
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    --idsl-bg: {dark['bgCanvas']};
    --idsl-bg-subtle: {dark['bgSurface']};
    --idsl-bg-elevated: {dark['bgElevated']};
    --idsl-border: {dark['border']};
    --idsl-text: {dark['textPrimary']};
    --idsl-text-secondary: {dark['textSecondary']};
    --idsl-text-muted: {dark['textMuted']};
    --idsl-accent-cyan-text: {dark['accentCyanText']};
    --idsl-accent-orange-text: {dark['accentOrangeText']};
    --idsl-success: {sem['success']['dark']};
    --idsl-warning: {sem['warning']['dark']};
    --idsl-danger: {sem['danger']['dark']};
    --idsl-info: {sem['info']['dark']};
    --idsl-shadow-sm: 0 2px 10px rgba(0, 0, 0, 0.32);
    --idsl-shadow-md: 0 12px 32px rgba(0, 0, 0, 0.45);
    --idsl-shadow-lg: 0 24px 56px rgba(0, 0, 0, 0.58);
    color-scheme: dark;
  }}
}}

/* Explicit Dark Theme Override */
[data-theme="dark"] {{
  --idsl-bg: {dark['bgCanvas']};
  --idsl-bg-subtle: {dark['bgSurface']};
  --idsl-bg-elevated: {dark['bgElevated']};
  --idsl-border: {dark['border']};
  --idsl-text: {dark['textPrimary']};
  --idsl-text-secondary: {dark['textSecondary']};
  --idsl-text-muted: {dark['textMuted']};
  --idsl-accent-cyan-text: {dark['accentCyanText']};
  --idsl-accent-orange-text: {dark['accentOrangeText']};
  --idsl-success: {sem['success']['dark']};
  --idsl-warning: {sem['warning']['dark']};
  --idsl-danger: {sem['danger']['dark']};
  --idsl-info: {sem['info']['dark']};
  --idsl-shadow-sm: 0 2px 10px rgba(0, 0, 0, 0.32);
  --idsl-shadow-md: 0 12px 32px rgba(0, 0, 0, 0.45);
  --idsl-shadow-lg: 0 24px 56px rgba(0, 0, 0, 0.58);
  color-scheme: dark;
}}
"""
    p_css = out / "tokens.css"
    p_css.write_text(tokens_css, encoding="utf-8")
    generated.append(p_css)

    # 3. Tailwind v4 @theme CSS
    tw4 = f"""/* Tailwind CSS v4 Brand Theme — Isaac Digital Solution Lab (IDSL)
   Import alongside @import "tailwindcss"; and ./tokens.css */

@theme {{
  --color-idsl-navy: {core['deepNavy']['hex']};
  --color-idsl-navy-deep: {dark['bgCanvas']};
  --color-idsl-navy-elevated: {dark['bgElevated']};
  --color-idsl-cyan: {core['cyanSky']['hex']};
  --color-idsl-cyan-bright: {dark['accentCyanText']};
  --color-idsl-cyan-deep: {light['accentCyanText']};
  --color-idsl-orange: {core['warmOrange']['hex']};
  --color-idsl-orange-bright: {dark['accentOrangeText']};
  --color-idsl-orange-deep: {light['accentOrangeText']};
  --color-idsl-slate: {core['coolSlate']['hex']};

  /* Semantic theme-aware colors (switch automatically with Light / Dark mode) */
  --color-surface: var(--idsl-bg);
  --color-surface-subtle: var(--idsl-bg-subtle);
  --color-surface-elevated: var(--idsl-bg-elevated);
  --color-line: var(--idsl-border);
  --color-ink: var(--idsl-text);
  --color-ink-secondary: var(--idsl-text-secondary);
  --color-ink-muted: var(--idsl-text-muted);

  --font-sans: {cfg['typography']['fallbackStack']};
  --font-mono: {cfg['typography']['monoStack']};
  --font-bangla: {cfg['typography']['banglaStack']};
}}
"""
    p_tw4 = out / "tailwind.theme.css"
    p_tw4.write_text(tw4, encoding="utf-8")
    generated.append(p_tw4)

    # 4. Tailwind v3 Preset JS
    tw3 = f"""// Tailwind CSS v3 Brand Preset — Isaac Digital Solution Lab (IDSL)
// Usage in tailwind.config.js: presets: [require('./brand-kit/design-system/tailwind.config.brand.js')]

module.exports = {{
  darkMode: ['class', '[data-theme="dark"]'],
  theme: {{
    extend: {{
      colors: {{
        idsl: {{
          navy: '{core['deepNavy']['hex']}',
          'navy-deep': '{dark['bgCanvas']}',
          'navy-elevated': '{dark['bgElevated']}',
          cyan: '{core['cyanSky']['hex']}',
          'cyan-bright': '{dark['accentCyanText']}',
          'cyan-deep': '{light['accentCyanText']}',
          orange: '{core['warmOrange']['hex']}',
          'orange-bright': '{dark['accentOrangeText']}',
          'orange-deep': '{light['accentOrangeText']}',
          slate: '{core['coolSlate']['hex']}',
        }},
      }},
      fontFamily: {{
        sans: ['Manrope', 'system-ui', '-apple-system', 'Segoe UI', 'Roboto', 'sans-serif'],
        mono: ['JetBrains Mono', 'ui-monospace', 'SFMono-Regular', 'Menlo', 'monospace'],
        bangla: ['Hind Siliguri', 'Noto Sans Bengali', 'Manrope', 'sans-serif'],
      }},
    }},
  }},
}};
"""
    p_tw3 = out / "tailwind.config.brand.js"
    p_tw3.write_text(tw3, encoding="utf-8")
    generated.append(p_tw3)

    # 5. Modular Brand Patterns (Orbital Swirl & Spark Grid in Light + Dark)
    for mode in ("light", "dark"):
        bg = "#F7F8FA" if mode == "light" else "#081226"
        arc_a = "#0E2148" if mode == "light" else "#FFFFFF"
        arc_b = "#18A4E0" if mode == "light" else "#38BDF8"
        spark = "#FF7A1C"
        op_arc = "0.06" if mode == "light" else "0.09"
        op_spark = "0.14" if mode == "light" else "0.18"

        orbit_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320" viewBox="0 0 320 320">
  <rect width="320" height="320" fill="{bg}"/>
  <g fill="none" stroke-linecap="round">
    <path d="M 80 160 A 80 80 0 0 1 200 90.7" stroke="{arc_a}" stroke-opacity="{op_arc}" stroke-width="14"/>
    <path d="M 240 160 A 80 80 0 0 1 120 229.3" stroke="{arc_b}" stroke-opacity="{op_arc}" stroke-width="14"/>
    <circle cx="160" cy="160" r="118" stroke="{arc_a}" stroke-opacity="{op_arc}" stroke-width="1" stroke-dasharray="4 10"/>
    <path d="M -80 0 A 80 80 0 0 1 40 -69.3" transform="translate(0, 320)" stroke="{arc_a}" stroke-opacity="{op_arc}" stroke-width="14"/>
    <path d="M 80 0 A 80 80 0 0 1 -40 69.3" transform="translate(320, 0)" stroke="{arc_b}" stroke-opacity="{op_arc}" stroke-width="14"/>
  </g>
  <g transform="translate(160 160) rotate(-32)">
    <rect x="-10" y="-10" width="20" height="20" rx="4" fill="{spark}" fill-opacity="{op_spark}"/>
  </g>
</svg>
"""
        p_orb = pat_dir / f"idsl-pattern-orbit-{mode}.svg"
        p_orb.write_text(orbit_svg, encoding="utf-8")
        generated.append(p_orb)

        dot_c = "#0E2148" if mode == "light" else "#38BDF8"
        dot_op = "0.10" if mode == "light" else "0.14"
        grid_op = "0.05" if mode == "light" else "0.07"
        spark_grid = f"""<svg xmlns="http://www.w3.org/2000/svg" width="160" height="160" viewBox="0 0 160 160">
  <rect width="160" height="160" fill="{bg}"/>
  <path d="M 160 0 L 0 0 0 160" fill="none" stroke="{dot_c}" stroke-opacity="{grid_op}" stroke-width="1"/>
  <circle cx="40" cy="40" r="1.5" fill="{dot_c}" fill-opacity="{dot_op}"/>
  <circle cx="120" cy="40" r="1.5" fill="{dot_c}" fill-opacity="{dot_op}"/>
  <circle cx="40" cy="120" r="1.5" fill="{dot_c}" fill-opacity="{dot_op}"/>
  <circle cx="120" cy="120" r="1.5" fill="{dot_c}" fill-opacity="{dot_op}"/>
  <g transform="translate(80 80) rotate(-32)">
    <rect x="-4.5" y="-4.5" width="9" height="9" rx="2" fill="{spark}" fill-opacity="{op_spark}"/>
  </g>
</svg>
"""
        p_grid = pat_dir / f"idsl-pattern-spark-grid-{mode}.svg"
        p_grid.write_text(spark_grid, encoding="utf-8")
        generated.append(p_grid)

        corner_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 240 240">
  <g fill="none" stroke-linecap="round">
    <path d="M 24 184 A 160 160 0 0 1 184 24" stroke="{arc_b}" stroke-width="10" stroke-opacity="0.75"/>
    <path d="M 56 184 A 128 128 0 0 1 184 56" stroke="{arc_a}" stroke-width="4" stroke-opacity="0.28" stroke-dasharray="6 10"/>
  </g>
  <g transform="translate(56 56) rotate(-32)">
    <rect x="-11" y="-11" width="22" height="22" rx="4.5" fill="{spark}"/>
  </g>
</svg>
"""
        p_cor = pat_dir / f"idsl-frame-corner-{mode}.svg"
        p_cor.write_text(corner_svg, encoding="utf-8")
        generated.append(p_cor)

    # 6. Dual-Mode Palette & WCAG Contrast Reference Sheets (Light + Dark PNGs)
    for mode in ("light", "dark"):
        is_dark = mode == "dark"
        bg = dark["bgCanvas"] if is_dark else "#FFFFFF"
        card_bg = dark["bgSurface"] if is_dark else "#F7F8FA"
        card_border = dark["border"] if is_dark else "#D8E1EC"
        ink = dark["textPrimary"] if is_dark else "#0E2148"
        sub = dark["textSecondary"] if is_dark else "#475569"
        logo_uri = svg_data_uri("idsl-horizontal-on-dark.svg" if is_dark else "idsl-horizontal-color.svg")

        mode_swatches = [
            ("Canvas BG", dark["bgCanvas"] if is_dark else light["bgCanvas"], "Page background"),
            ("Subtle Surface", dark["bgSurface"] if is_dark else light["bgSubtle"], "Cards & containers"),
            ("Elevated Surface", dark["bgElevated"] if is_dark else light["bgElevated"], "Modals & hover states"),
            ("Border / Line", dark["border"] if is_dark else light["border"], "Dividers & inputs"),
            ("Primary Ink", dark["textPrimary"] if is_dark else light["textPrimary"], "Headlines & body"),
            ("Cyan Text Accent", dark["accentCyanText"] if is_dark else light["accentCyanText"], "WCAG AA link / label"),
            ("Orange Text Accent", dark["accentOrangeText"] if is_dark else light["accentOrangeText"], "WCAG AA callout"),
        ]

        contrast_pairs = (
            [
                ("Primary Text on Canvas", dark["textPrimary"], dark["bgCanvas"]),
                ("Secondary Text on Navy", dark["textSecondary"], dark["bgSurface"]),
                ("Bright Cyan on Navy", dark["accentCyanText"], dark["bgSurface"]),
                ("Warm Orange on Navy", dark["accentOrangeText"], dark["bgSurface"]),
                ("Deep Navy on Cyan Button", core["deepNavy"]["hex"], core["cyanSky"]["hex"]),
                ("Deep Navy on Orange CTA", core["deepNavy"]["hex"], core["warmOrange"]["hex"]),
            ]
            if is_dark
            else [
                ("Deep Navy on White", core["deepNavy"]["hex"], "#FFFFFF"),
                ("Cool Slate on White", core["coolSlate"]["hex"], "#FFFFFF"),
                ("Deep Cyan Text on White", light["accentCyanText"], "#FFFFFF"),
                ("Deep Orange Text on White", light["accentOrangeText"], "#FFFFFF"),
                ("White on Deep Navy", "#FFFFFF", core["deepNavy"]["hex"]),
                ("Deep Navy on Warm Orange", core["deepNavy"]["hex"], core["warmOrange"]["hex"]),
            ]
        )

        core_cards = ""
        for label, key in [
            ("Deep Navy", "deepNavy"),
            ("Cyan-Sky", "cyanSky"),
            ("Warm Orange", "warmOrange"),
            ("Cool Slate", "coolSlate"),
        ]:
            c = core[key]
            core_cards += f"""
            <div class="swatch-card">
              <div class="swatch-color" style="background:{c['hex']}"></div>
              <div class="swatch-body">
                <div class="swatch-title">{label}</div>
                <div class="swatch-hex">{c['hex']}</div>
                <div class="swatch-meta">RGB {c['rgb']} · CMYK {c['cmyk']}</div>
                <div class="swatch-meta">Pantone ~{c['pantone']} · {c['role']}</div>
              </div>
            </div>
            """

        sem_pills = ""
        for name, hx, desc in mode_swatches:
            sem_pills += f"""
            <div class="sem-row">
              <div class="sem-chip" style="background:{hx};border:1px solid {card_border}"></div>
              <div>
                <div class="sem-name">{name} <span>{hx}</span></div>
                <div class="sem-desc">{desc}</div>
              </div>
            </div>
            """

        wcag_rows = ""
        for label, fg, bg_c in contrast_pairs:
            ratio = contrast_ratio(fg, bg_c)
            badge = wcag_badge(ratio)
            wcag_rows += f"""
            <div class="wcag-row">
              <div class="wcag-sample" style="color:{fg};background:{bg_c};border:1px solid {card_border}">Aa</div>
              <div class="wcag-info">
                <div class="wcag-label">{label}</div>
                <div class="wcag-codes">{fg} on {bg_c}</div>
              </div>
              <div class="wcag-score">{ratio:.2f}:1 <b>{badge}</b></div>
            </div>
            """

        html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
{font_face_css()}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  width: 1920px; height: 1080px; overflow: hidden;
  background: {bg}; color: {ink};
  font-family: 'Manrope', sans-serif;
  padding: 58px 72px;
  display: flex; flex-direction: column; justify-content: space-between;
}}
.top {{ display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid {card_border}; padding-bottom: 26px; }}
.top img {{ height: 64px; }}
.badge {{
  padding: 8px 18px; border-radius: 999px; font-weight: 700; font-size: 15px; letter-spacing: 0.08em; text-transform: uppercase;
  background: {card_bg}; border: 1px solid {card_border}; color: {'#38BDF8' if is_dark else '#0369A1'};
}}
h1 {{ font-size: 38px; font-weight: 800; letter-spacing: -0.02em; margin-top: 22px; }}
.lead {{ color: {sub}; font-size: 18px; margin-top: 6px; }}
.core-grid {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 22px; margin-top: 24px; }}
.swatch-card {{ background: {card_bg}; border: 1px solid {card_border}; border-radius: 16px; overflow: hidden; }}
.swatch-color {{ height: 112px; }}
.swatch-body {{ padding: 16px 18px; }}
.swatch-title {{ font-size: 20px; font-weight: 800; }}
.swatch-hex {{ font-size: 16px; font-weight: 700; color: {'#38BDF8' if is_dark else '#0369A1'}; margin: 3px 0 8px; }}
.swatch-meta {{ font-size: 13px; color: {sub}; line-height: 1.45; }}
.lower {{ display: grid; grid-template-columns: 1.1fr 1fr; gap: 28px; margin-top: 24px; flex: 1; }}
.panel {{ background: {card_bg}; border: 1px solid {card_border}; border-radius: 16px; padding: 22px 26px; }}
.panel h2 {{ font-size: 18px; font-weight: 800; letter-spacing: 0.04em; text-transform: uppercase; color: {'#FF8F3F' if is_dark else '#C2410C'}; margin-bottom: 16px; }}
.sem-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px 18px; }}
.sem-row {{ display: flex; align-items: center; gap: 12px; }}
.sem-chip {{ width: 38px; height: 38px; border-radius: 10px; flex-shrink: 0; }}
.sem-name {{ font-size: 15px; font-weight: 700; }}
.sem-name span {{ font-weight: 600; color: {sub}; margin-left: 6px; font-size: 13px; }}
.sem-desc {{ font-size: 13px; color: {sub}; }}
.wcag-list {{ display: flex; flex-direction: column; gap: 10px; }}
.wcag-row {{ display: flex; align-items: center; gap: 14px; padding: 8px 12px; border-radius: 10px; background: {bg}; border: 1px solid {card_border}; }}
.wcag-sample {{ width: 46px; height: 36px; border-radius: 8px; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 16px; flex-shrink: 0; }}
.wcag-info {{ flex: 1; }}
.wcag-label {{ font-size: 14px; font-weight: 700; }}
.wcag-codes {{ font-size: 12px; color: {sub}; }}
.wcag-score {{ font-size: 14px; font-weight: 700; color: {sub}; }}
.wcag-score b {{ margin-left: 6px; padding: 3px 8px; border-radius: 6px; background: {'rgba(56,189,248,0.16)' if is_dark else 'rgba(14,33,72,0.08)'}; color: {'#38BDF8' if is_dark else '#0E2148'}; font-size: 12px; }}
</style>
</head>
<body>
  <div class="top">
    <img src="{logo_uri}" alt="IDSL">
    <div class="badge">{mode.upper()} MODE · COLOUR &amp; ACCESSIBILITY SYSTEM</div>
  </div>
  <div>
    <h1>Brand Palette &amp; {mode.title()} Mode Tokens</h1>
    <p class="lead">Core brand anchors paired with contrast-verified {mode}-mode UI surfaces, borders, and accessible text accents.</p>
  </div>
  <div class="core-grid">{core_cards}</div>
  <div class="lower">
    <div class="panel">
      <h2>{mode.title()} Mode Semantic Tokens</h2>
      <div class="sem-grid">{sem_pills}</div>
    </div>
    <div class="panel">
      <h2>WCAG Contrast Verification</h2>
      <div class="wcag-list">{wcag_rows}</div>
    </div>
  </div>
</body>
</html>"""
        p_png = out / f"palette-{mode}.png"
        render_html_to_png(html, p_png, 1920, 1080)
        generated.append(p_png)

    return generated


if __name__ == "__main__":
    files = build_design_system()
    print(f"Generated {len(files)} design-system files.")
