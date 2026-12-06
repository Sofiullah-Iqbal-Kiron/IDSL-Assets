"""Generate the IDSL Master Brand Book (HTML + 8-page PDF) and Interactive Light/Dark Brand Portal (outputs/index.html)."""
from __future__ import annotations

from pathlib import Path

from common import (
    BRAND_KIT,
    contrast_ratio,
    font_face_css,
    load_config,
    render_html_to_pdf,
    svg_data_uri,
    wcag_badge,
)


def build_brand_book_and_portal() -> list[Path]:
    cfg = load_config()
    bb_dir = BRAND_KIT / "brand-book"
    bb_dir.mkdir(parents=True, exist_ok=True)
    generated: list[Path] = []

    b = cfg["brand"]
    c = cfg["contact"]
    pal = cfg["palette"]
    core = pal["core"]
    light = pal["light"]
    dark = pal["dark"]
    ff = font_face_css(relative_to=bb_dir)

    # Inline data URIs for self-contained PDF Brand Book
    u_sym_c = svg_data_uri("idsl-symbol-color.svg")
    u_sym_d = svg_data_uri("idsl-symbol-on-dark.svg")
    u_sym_b = svg_data_uri("idsl-symbol-black.svg")
    u_sym_w = svg_data_uri("idsl-symbol-white.svg")
    u_sym_s = svg_data_uri("idsl-symbol-small.svg")
    u_h_c = svg_data_uri("idsl-horizontal-color.svg")
    u_h_d = svg_data_uri("idsl-horizontal-on-dark.svg")
    u_ht_c = svg_data_uri("idsl-horizontal-tagline-color.svg")
    u_ht_d = svg_data_uri("idsl-horizontal-tagline-on-dark.svg")
    u_st_c = svg_data_uri("idsl-stacked-tagline-color.svg")
    u_st_d = svg_data_uri("idsl-stacked-tagline-on-dark.svg")

    # ==================================================================
    # 1. Master Brand Identity Book (8-page Landscape A4 PDF)
    # ==================================================================
    wcag_checks = [
        ("Navy on White", core["deepNavy"]["hex"], "#FFFFFF"),
        ("Slate on White", core["coolSlate"]["hex"], "#FFFFFF"),
        ("Cyan Text on White", light["accentCyanText"], "#FFFFFF"),
        ("Orange Text on White", light["accentOrangeText"], "#FFFFFF"),
        ("White on Deep Navy", "#FFFFFF", core["deepNavy"]["hex"]),
        ("Bright Cyan on Navy", dark["accentCyanText"], core["deepNavy"]["hex"]),
        ("Bright Orange on Navy", dark["accentOrangeText"], core["deepNavy"]["hex"]),
        ("Navy on Warm Orange", core["deepNavy"]["hex"], core["warmOrange"]["hex"]),
    ]
    wcag_html = "".join(
        f"""<tr>
          <td><span class="chip" style="color:{fg};background:{bg};border:1px solid #CBD5E1">Aa</span> {lbl}</td>
          <td><code>{fg}</code> on <code>{bg}</code></td>
          <td><strong>{contrast_ratio(fg, bg):.2f}:1</strong></td>
          <td><span class="tag-pill">{wcag_badge(contrast_ratio(fg, bg))}</span></td>
        </tr>"""
        for lbl, fg, bg in wcag_checks
    )

    bb_html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Isaac Digital Solution Lab (IDSL) — Brand Identity Book</title>
<style>
{ff}
@page {{ size: 297mm 210mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; color: #0E2148; background: #FFFFFF; }}
.pg {{
  width: 297mm; height: 210mm; position: relative; overflow: hidden;
  padding: 15mm 18mm 14mm; display: flex; flex-direction: column; justify-content: space-between;
  page-break-after: always; break-after: page;
}}
.pg:last-child {{ page-break-after: auto; break-after: auto; }}
.pg.dark {{ background: radial-gradient(circle at 82% 24%, #183673 0%, #0E2148 56%, #081226 100%); color: #FFFFFF; }}
.pg.light {{ background: #FFFFFF; color: #0E2148; }}
.stripe {{ position: absolute; left: 0; bottom: 0; right: 0; height: 2.6mm; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 68%, #FF7A1C 100%); }}
.head {{ display: flex; justify-content: space-between; align-items: center; padding-bottom: 4mm; border-bottom: 0.3mm solid rgba(148,163,184,0.3); }}
.head img {{ height: 10mm; }}
.sec-id {{ font-size: 8.5pt; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: #18A4E0; }}
.kicker {{ font-size: 8.5pt; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: #FF7A1C; margin-bottom: 2mm; }}
h1 {{ font-size: 32pt; font-weight: 800; line-height: 1.08; letter-spacing: -0.025em; }}
h2 {{ font-size: 21pt; font-weight: 800; line-height: 1.15; letter-spacing: -0.02em; }}
.lead {{ font-size: 10.5pt; line-height: 1.55; opacity: 0.85; margin-top: 2mm; max-width: 195mm; }}
.grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; }}
.grid-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 5.5mm; }}
.grid-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 4.5mm; }}
.card {{ border-radius: 3.5mm; padding: 5mm; border: 0.3mm solid #D8E1EC; background: #F7F8FA; }}
.pg.dark .card {{ background: rgba(21,45,94,0.75); border-color: #243F78; }}
.card h3 {{ font-size: 11pt; font-weight: 800; margin-bottom: 2mm; }}
.card p {{ font-size: 8.8pt; line-height: 1.5; color: #475569; }}
.pg.dark .card p {{ color: #CBD5E1; }}
.stage {{
  border-radius: 3.5mm; padding: 6mm; display: flex; flex-direction: column; align-items: center; justify-content: center;
  min-height: 38mm; border: 0.3mm solid #D8E1EC; gap: 3mm;
}}
.stage.s-light {{ background: #FFFFFF; color: #0E2148; }}
.stage.s-dark {{ background: #0E2148; color: #FFFFFF; border-color: #243F78; }}
.stage.s-black {{ background: #F8FAFC; color: #0E2148; }}
.stage img {{ max-height: 22mm; max-width: 100%; }}
.stage small {{ font-size: 7.5pt; font-weight: 700; opacity: 0.78; letter-spacing: 0.06em; text-transform: uppercase; }}
.swatch {{ border-radius: 3mm; overflow: hidden; border: 0.3mm solid #D8E1EC; background: #FFFFFF; }}
.swatch .fill {{ height: 18mm; }}
.swatch .meta {{ padding: 3mm; font-size: 7.6pt; line-height: 1.45; color: #475569; }}
.swatch .meta b {{ display: block; font-size: 9.5pt; color: #0E2148; margin-bottom: 0.6mm; }}
table {{ width: 100%; border-collapse: collapse; font-size: 8.2pt; }}
th {{ text-align: left; padding: 2.2mm 2.5mm; background: #0E2148; color: #FFFFFF; font-size: 7.5pt; text-transform: uppercase; letter-spacing: 0.08em; }}
td {{ padding: 2mm 2.5mm; border-bottom: 0.25mm solid #E2E8F0; }}
.chip {{ display: inline-block; width: 9mm; text-align: center; border-radius: 1.5mm; font-weight: 800; font-size: 7.5pt; margin-right: 2mm; padding: 0.5mm 0; }}
.tag-pill {{ display: inline-block; padding: 0.5mm 2.2mm; border-radius: 99px; background: rgba(24,164,224,0.14); color: #0369A1; font-weight: 800; font-size: 7.2pt; }}
.dont {{ border-left: 1.2mm solid #BE123C; background: #FFF1F2; border-radius: 2.5mm; padding: 3.5mm 4mm; font-size: 8.5pt; line-height: 1.45; color: #881337; }}
.dont b {{ display: block; margin-bottom: 1mm; color: #9F1239; }}
.foot {{ display: flex; justify-content: space-between; font-size: 7.8pt; opacity: 0.72; padding-top: 3mm; border-top: 0.25mm solid rgba(148,163,184,0.3); }}
code {{ font-family: monospace; font-size: 8pt; }}
</style>
</head>
<body>

<!-- PAGE 1: COVER -->
<section class="pg dark">
  <div class="stripe"></div>
  <div class="head"><div class="sec-id">Brand Identity Manual · v1.0</div><div class="sec-id">Light &amp; Dark System · 2026</div></div>
  <div style="display:flex;align-items:center;justify-content:space-between;gap:14mm;">
    <div style="max-width:170mm;">
      <img src="{u_ht_d}" alt="IDSL" style="height:30mm;margin-bottom:8mm;">
      <h1>Complete Brand Identity &amp; Design System</h1>
      <p class="lead">Logo architecture, dual-mode Light &amp; Dark UI tokens, typography, graphic patterns, motion standards, corporate stationery, physical signage, and digital handover for <strong>{b['fullName']}</strong>.</p>
    </div>
    <img src="{u_sym_d}" alt="IDSL Symbol" style="width:66mm;opacity:0.95;">
  </div>
  <div class="foot"><span>{b['fullName']} · {b['location']}</span><span>{c['websiteDisplay']} · {b['tagline']}</span></div>
</section>

<!-- PAGE 2: BRAND STRATEGY & VOICE -->
<section class="pg light">
  <div class="stripe"></div>
  <div class="head"><img src="{u_h_c}" alt="IDSL"><div class="sec-id">01 · Brand Foundation</div></div>
  <div>
    <div class="kicker">Who We Are</div>
    <h2>Approachable engineering built around a continuous partnership.</h2>
    <p class="lead">IDSL is a Dhaka-based software &amp; IT partner building websites, custom applications, and business automation for Bangladeshi SMEs and global clients. Our mark — the <strong>Orbital Swirl + Slanted Spark-S</strong> — visually embodies two partners orbiting a shared solution.</p>
  </div>
  <div class="grid-3">
    <div class="card"><h3>Brand Promise</h3><p><strong>“{b['tagline']}”</strong> — We don’t toss code over a wall. We stay alongside clients through discovery, launch, and long-term IT care.</p></div>
    <div class="card"><h3>Personality</h3><p><strong>Approachable · Trustworthy · Kinetic · Modular · Clear.</strong> Never cluttered clipart, never cold corporate jargon.</p></div>
    <div class="card"><h3>Voice &amp; Tone</h3><p>Speak in plain, confident English (and clear Bangla when local). Lead with the client’s problem and measurable fix, not buzzwords.</p></div>
  </div>
  <div class="grid-2">
    <div class="card"><h3>Primary Naming Hierarchy</h3><p><strong>Hero Short Name:</strong> <code>IDSL</code> (bold, instant recognition)<br><strong>Full Name:</strong> <code>Isaac Digital Solution Lab</code><br><strong>Secondary Tagline:</strong> <code>let’s fix your issues together</code></p></div>
    <div class="card"><h3>Core Service Pillars</h3><p><strong>01</strong> Web &amp; Full-Stack Engineering &nbsp;·&nbsp; <strong>02</strong> Business Automation &amp; AI &nbsp;·&nbsp; <strong>03</strong> Hands-On IT &amp; Tech Support.</p></div>
  </div>
  <div class="foot"><span>IDSL Brand Identity Manual</span><span>Page 02 / 08</span></div>
</section>

<!-- PAGE 3: LOGO SYSTEM (LIGHT & DARK) -->
<section class="pg light">
  <div class="stripe"></div>
  <div class="head"><img src="{u_h_c}" alt="IDSL"><div class="sec-id">02 · Logo Lockups (Light &amp; Dark)</div></div>
  <div>
    <div class="kicker">Master Marks</div>
    <h2>Optically balanced across light surfaces, deep navy, and 16 px icons.</h2>
  </div>
  <div class="grid-3">
    <div class="stage s-light"><img src="{u_h_c}" alt=""><small>Horizontal · Light Mode (*-color)</small></div>
    <div class="stage s-dark"><img src="{u_h_d}" alt=""><small>Horizontal · Dark Mode (*-on-dark)</small></div>
    <div class="stage s-light"><img src="{u_ht_c}" alt=""><small>Horizontal + Tagline · Light</small></div>
    <div class="stage s-dark"><img src="{u_st_d}" alt=""><small>Stacked + Tagline · Dark</small></div>
    <div class="stage s-light"><img src="{u_st_c}" alt=""><small>Stacked + Tagline · Light</small></div>
    <div class="stage s-black">
      <div style="display:flex;gap:8mm;align-items:center;">
        <img src="{u_sym_b}" alt="" style="height:17mm;">
        <img src="{u_sym_s}" alt="" style="height:12mm;">
        <div style="background:#0E2148;padding:3mm;border-radius:2.5mm;"><img src="{u_sym_w}" alt="" style="height:14mm;"></div>
      </div>
      <small>1-Colour · 16px Small Cut · Reversed</small>
    </div>
  </div>
  <div class="foot"><span>All master SVGs use outlined paths — never retype wordmarks.</span><span>Page 03 / 08</span></div>
</section>

<!-- PAGE 4: CLEAR SPACE, MIN SIZES & DON'TS -->
<section class="pg light">
  <div class="stripe"></div>
  <div class="head"><img src="{u_h_c}" alt="IDSL"><div class="sec-id">03 · Usage Rules &amp; Safeguards</div></div>
  <div class="grid-2">
    <div class="card">
      <h3>Clear Space &amp; Minimum Sizing</h3>
      <p style="margin-bottom:3mm;">Maintain at least <strong>1 × S-diamond height (~27% of symbol height)</strong> clear space on all four sides of any lockup.</p>
      <table>
        <thead><tr><th>Lockup</th><th>Min Screen</th><th>Min Print</th></tr></thead>
        <tbody>
          <tr><td>Horizontal</td><td>140 px</td><td>35 mm</td></tr>
          <tr><td>Horizontal + Tagline</td><td>220 px</td><td>55 mm</td></tr>
          <tr><td>Stacked</td><td>110 px</td><td>28 mm</td></tr>
          <tr><td>Symbol (standard)</td><td>32 px</td><td>8 mm</td></tr>
          <tr><td>Symbol Small Cut</td><td>16 px</td><td>—</td></tr>
        </tbody>
      </table>
    </div>
    <div class="card">
      <h3>Light vs Dark Selection Rule</h3>
      <p style="margin-bottom:3mm;"><strong>Light surfaces (#FFFFFF / #F7F8FA):</strong> Always use <code>*-color.*</code> (Deep Navy + Cyan-Sky + Warm Orange).</p>
      <p style="margin-bottom:3mm;"><strong>Dark surfaces (#0E2148 / #081226):</strong> Always use <code>*-on-dark.*</code> (optically thinned white + Cyan-Sky + Warm Orange — prevents halation bloom).</p>
      <p><strong>Stamps / 1-Colour Print / Invoices:</strong> Use <code>*-mono-navy.*</code>, <code>*-black.*</code>, or <code>*-white.*</code>.</p>
    </div>
  </div>
  <div>
    <div class="kicker">Misuse Don’ts</div>
    <div class="grid-4">
      <div class="dont"><b>Never stretch or tilt</b>Keep exact aspect ratio and original Orbital Swirl orientation.</div>
      <div class="dont"><b>No unapproved colours</b>Never add gradients, drop shadows, neon glows, or outlines.</div>
      <div class="dont"><b>Never retype IDSL</b>Always place the provided outlined SVG or high-res PNG master.</div>
      <div class="dont"><b>Never mismatch mode</b>Do not put <code>*-color</code> on dark navy or busy photos.</div>
    </div>
  </div>
  <div class="foot"><span>IDSL Brand Identity Manual</span><span>Page 04 / 08</span></div>
</section>

<!-- PAGE 5: COLOUR SYSTEM & LIGHT/DARK ARCHITECTURE -->
<section class="pg light">
  <div class="stripe"></div>
  <div class="head"><img src="{u_h_c}" alt="IDSL"><div class="sec-id">04 · Colour System (Light &amp; Dark Modes)</div></div>
  <div class="grid-4">
    <div class="swatch"><div class="fill" style="background:{core['deepNavy']['hex']}"></div><div class="meta"><b>Deep Navy · {core['deepNavy']['hex']}</b>RGB {core['deepNavy']['rgb']}<br>CMYK {core['deepNavy']['cmyk']}<br>Pantone ~{core['deepNavy']['pantone']}</div></div>
    <div class="swatch"><div class="fill" style="background:{core['cyanSky']['hex']}"></div><div class="meta"><b>Cyan-Sky · {core['cyanSky']['hex']}</b>RGB {core['cyanSky']['rgb']}<br>CMYK {core['cyanSky']['cmyk']}<br>Pantone ~{core['cyanSky']['pantone']}</div></div>
    <div class="swatch"><div class="fill" style="background:{core['warmOrange']['hex']}"></div><div class="meta"><b>Warm Orange · {core['warmOrange']['hex']}</b>RGB {core['warmOrange']['rgb']}<br>CMYK {core['warmOrange']['cmyk']}<br>Pantone ~{core['warmOrange']['pantone']}</div></div>
    <div class="swatch"><div class="fill" style="background:{core['coolSlate']['hex']}"></div><div class="meta"><b>Cool Slate · {core['coolSlate']['hex']}</b>RGB {core['coolSlate']['rgb']}<br>CMYK {core['coolSlate']['cmyk']}<br>Pantone ~{core['coolSlate']['pantone']}</div></div>
  </div>
  <div class="grid-2" style="align-items:start;">
    <div class="card">
      <h3>Dual-Mode Surface Hierarchy</h3>
      <p><strong>Light Mode:</strong> Canvas <code>#FFFFFF</code> · Subtle <code>#F7F8FA</code> · Border <code>#D8E1EC</code> · Primary Ink <code>#0E2148</code> · Accessible Cyan Text <code>#0369A1</code> · Accessible Orange Text <code>#C2410C</code>.</p>
      <p style="margin-top:2.5mm;"><strong>Dark Mode:</strong> Deep Canvas <code>#081226</code> · Brand Surface <code>#0E2148</code> · Elevated Card <code>#152D5E</code> · Border <code>#243F78</code> · Ink <code>#F8FAFC</code> · Bright Cyan <code>#38BDF8</code> · Warm Orange <code>#FF8F3F</code>.</p>
      <p style="margin-top:2.5mm;"><strong>Colour Balance:</strong> 60% Neutral/Navy canvas · 25% Secondary surface · 10% Cyan-Sky · 5% Warm Orange focal spark.</p>
    </div>
    <div>
      <table>
        <thead><tr><th>Pairing</th><th>HEX Values</th><th>Ratio</th><th>WCAG</th></tr></thead>
        <tbody>{wcag_html}</tbody>
      </table>
    </div>
  </div>
  <div class="foot"><span>Tokens ready in design-system/tokens.css, tokens.json &amp; Tailwind configs.</span><span>Page 05 / 08</span></div>
</section>

<!-- PAGE 6: TYPOGRAPHY & MULTILINGUAL PAIRING -->
<section class="pg light">
  <div class="stripe"></div>
  <div class="head"><img src="{u_h_c}" alt="IDSL"><div class="sec-id">05 · Typography System</div></div>
  <div class="grid-2">
    <div class="card">
      <div class="kicker">Primary Brand Font</div>
      <div style="font-size:36pt;font-weight:800;letter-spacing:-0.03em;line-height:1.05;margin:2mm 0;">Manrope</div>
      <p>Open-source geometric grotesque (SIL OFL, bundled in <code>final-assets/fonts/manrope/</code>). Crisp round terminals mirror the Orbital Swirl hooks.</p>
      <div style="margin-top:4mm;font-size:11pt;line-height:1.7;">
        <div style="font-weight:800;">ExtraBold 800 — Display, Hero Headlines &amp; IDSL</div>
        <div style="font-weight:700;">Bold 700 — Section Titles, Buttons &amp; Subheadings</div>
        <div style="font-weight:600;">SemiBold 600 — UI Labels &amp; Navigation</div>
        <div style="font-weight:400;">Regular 400 — Body Copy, Proposals &amp; Docs</div>
      </div>
    </div>
    <div style="display:flex;flex-direction:column;gap:5mm;">
      <div class="card">
        <div class="kicker">Code &amp; Developer UI Pairing</div>
        <h3>JetBrains Mono</h3>
        <p style="font-family:monospace;font-size:9.5pt;color:#0369A1;margin-top:1.5mm;">const idsl = solve({{ clarity: true, speed: "fast" }});</p>
        <p style="margin-top:2mm;">Use for API docs, CLI outputs, invoice numbers, version tags, and technical dashboards.</p>
      </div>
      <div class="card">
        <div class="kicker">Bangla Bilingual Pairing (Local BD Comms)</div>
        <h3>Hind Siliguri / Noto Sans Bengali</h3>
        <p style="margin-top:1.5mm;">Recommended companion for Bengali social campaigns, local SME proposals, banners, and bilingual UI so geometric proportions harmonize seamlessly with Manrope.</p>
      </div>
    </div>
  </div>
  <div class="foot"><span>Web fallback: 'Manrope', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif</span><span>Page 06 / 08</span></div>
</section>

<!-- PAGE 7: GRAPHIC SYSTEM & MOTION IDENTITY -->
<section class="pg dark">
  <div class="stripe"></div>
  <div class="head"><img src="{u_h_d}" alt="IDSL"><div class="sec-id">06 · Graphic System &amp; Motion</div></div>
  <div>
    <div class="kicker">Kinetic Visual Language</div>
    <h2>Derived directly from the Orbital Swirl &amp; Slanted Spark-S.</h2>
  </div>
  <div class="grid-3">
    <div class="card">
      <h3>Modular SVG Patterns</h3>
      <p>Seamless <code>idsl-pattern-orbit</code> and <code>idsl-pattern-spark-grid</code> tiles (in both Light &amp; Dark modes) give web heroes, decks, and signage subtle technical depth without clutter.</p>
    </div>
    <div class="card">
      <h3>Motion Principles</h3>
      <p><strong>Spark First → Orbit Lock → Still Hold.</strong> Easing: <code>cubic-bezier(0.22, 1, 0.36, 1)</code>. Always honour <code>prefers-reduced-motion</code> on web.</p>
    </div>
    <div class="card">
      <h3>Ready Social Videos</h3>
      <p>6 verified exports in <code>outputs/motion/</code>: YouTube 16:9 intro, Reels/Shorts 9:16, Square 1:1 light→dark flip, LinkedIn/X 16:9 promo, and 4s seamless loop MP4 + GIF.</p>
    </div>
  </div>
  <div class="card" style="display:flex;justify-content:space-between;align-items:center;">
    <div>
      <h3>Editable Motion Source Projects</h3>
      <p>All 5 HyperFrames compositions live in <code>final-assets/motion-projects/</code> so your team can update headlines, promos, or durations anytime.</p>
    </div>
    <div style="font-family:monospace;font-size:9pt;color:#38BDF8;">16:9 · 9:16 · 1:1 · GIF · SVG</div>
  </div>
  <div class="foot"><span>IDSL Brand Identity Manual</span><span>Page 07 / 08</span></div>
</section>

<!-- PAGE 8: COMPLETE KIT INDEX & TRADEMARK CHECKLIST -->
<section class="pg light">
  <div class="stripe"></div>
  <div class="head"><img src="{u_h_c}" alt="IDSL"><div class="sec-id">07 · Deliverables &amp; Governance</div></div>
  <div class="grid-2">
    <div class="card">
      <h3>Complete Asset Directory (final-assets/outputs/)</h3>
      <p style="line-height:1.7;">
        <strong>digital/</strong> — Outlined SVG &amp; PNG masters (all 5 colourways)<br>
        <strong>web/</strong> — Favicons (16/32/48/.ico), PWA icons, manifest, head snippet<br>
        <strong>design-system/</strong> — Light &amp; Dark CSS/JSON/Tailwind tokens, palette sheets, SVG patterns<br>
        <strong>stationery/</strong> — Light &amp; Dark Business Cards, Letterhead, Office Pad, Invoice, Proposal Covers, ID Badges, DL Envelopes, Corporate Stamps<br>
        <strong>signage/</strong> — Dark &amp; Light Office Signboards, Reception Plaques, Roll-Up Banners<br>
        <strong>social/</strong> — Avatars, LinkedIn/FB/YouTube/X/GitHub banners, OG cards, post/story/thumbnail templates, Zoom/Meet backgrounds (Light &amp; Dark)<br>
        <strong>motion/</strong> — 5 MP4s, 1 looping GIF, 1 CSS-animated SVG<br>
        <strong>comms-and-dev/</strong> — 8-slide Pitch Decks (Light &amp; Dark PDF), Email Signatures, Dual-Mode Transactional Email, GitHub adaptive README kit
      </p>
    </div>
    <div style="display:flex;flex-direction:column;gap:5mm;">
      <div class="card">
        <h3>Updating Contact Info (10 Seconds)</h3>
        <p>Edit <code>final-assets/src/brand_kit/brand-config.json</code> with final domain, phone, email, or team member details and run:<br><code>.venv/bin/python final-assets/src/brand_kit/build_brand_kit.py</code></p>
      </div>
      <div class="card">
        <h3>DPDT Bangladesh Trademark Checklist</h3>
        <p>Before filing at <code>dpdt.gov.bd</code> (<strong>Class 9</strong> Software &amp; <strong>Class 42</strong> IT/Software Services), run a formal Form TM-4 clearance search with a Bangladeshi IP practitioner using <code>idsl-symbol-black.svg</code> and <code>idsl-horizontal-black.svg</code>.</p>
      </div>
    </div>
  </div>
  <div class="foot"><span>{b['fullName']} · {b['location']}</span><span>Page 08 / 08</span></div>
</section>

</body>
</html>"""

    p_bb_html = bb_dir / "idsl-brand-book.html"
    p_bb_pdf = bb_dir / "IDSL-Brand-Book.pdf"
    p_bb_html.write_text(bb_html, encoding="utf-8")
    render_html_to_pdf(p_bb_html, p_bb_pdf)
    generated.extend([p_bb_html, p_bb_pdf])

    # ==================================================================
    # 2. Interactive Brand Portal (final-assets/outputs/index.html)
    #    Live Light & Dark mode switcher + one-click HEX copy + every asset linked!
    # ==================================================================
    portal_html = f"""<!doctype html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{b['shortName']} · {b['fullName']} — Complete Brand Kit Portal</title>
<link rel="icon" type="image/svg+xml" href="web/favicon.svg">
<link rel="stylesheet" href="design-system/tokens.css">
<style>
{font_face_css(relative_to=BRAND_KIT)}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  font-family: var(--idsl-font-sans);
  background: var(--idsl-bg);
  color: var(--idsl-text);
  line-height: 1.55;
  transition: background 240ms var(--idsl-ease), color 240ms var(--idsl-ease);
}}
a {{ color: var(--idsl-accent-cyan-text); text-decoration: none; font-weight: 600; }}
a:hover {{ text-decoration: underline; }}
.topbar {{
  position: sticky; top: 0; z-index: 40;
  backdrop-filter: blur(14px);
  background: color-mix(in srgb, var(--idsl-bg) 86%, transparent);
  border-bottom: 1px solid var(--idsl-border);
}}
.topbar-in {{
  max-width: 1280px; margin: 0 auto; padding: 14px 24px;
  display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap;
}}
.brand-mark img {{ height: 40px; }}
.logo-for-dark {{ display: none !important; }}
.logo-for-light {{ display: block !important; }}
[data-theme="dark"] .logo-for-dark {{ display: block !important; }}
[data-theme="dark"] .logo-for-light {{ display: none !important; }}
.nav {{ display: flex; gap: 18px; flex-wrap: wrap; font-size: 14px; font-weight: 700; }}
.nav a {{ color: var(--idsl-text-secondary); }}
.nav a:hover {{ color: var(--idsl-text); text-decoration: none; }}
.theme-btn {{
  display: inline-flex; align-items: center; gap: 8px;
  padding: 9px 16px; border-radius: 999px; cursor: pointer;
  border: 1px solid var(--idsl-border);
  background: var(--idsl-bg-subtle); color: var(--idsl-text);
  font: 700 13px var(--idsl-font-sans);
}}
.theme-btn:hover {{ border-color: #18A4E0; }}
.wrap {{ max-width: 1280px; margin: 0 auto; padding: 40px 24px 80px; }}
.hero {{
  position: relative; overflow: hidden;
  border-radius: 24px; padding: 48px 44px;
  border: 1px solid var(--idsl-border);
  background: var(--idsl-bg-subtle);
  display: grid; grid-template-columns: 1.35fr 0.65fr; gap: 32px; align-items: center;
}}
.hero::after {{
  content: ''; position: absolute; left: 0; bottom: 0; right: 0; height: 5px;
  background: linear-gradient(90deg, #0E2148, #18A4E0, #FF7A1C);
}}
.kicker {{ font-size: 12px; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: var(--idsl-accent-orange-text); }}
.hero h1 {{ font-size: clamp(28px, 4vw, 44px); font-weight: 800; letter-spacing: -0.025em; line-height: 1.1; margin: 10px 0 14px; }}
.hero p {{ color: var(--idsl-text-secondary); font-size: 16px; max-width: 620px; }}
.hero-actions {{ display: flex; gap: 12px; flex-wrap: wrap; margin-top: 24px; }}
.btn {{
  display: inline-flex; align-items: center; gap: 8px; padding: 11px 20px; border-radius: 999px;
  font-weight: 800; font-size: 14px; text-decoration: none !important;
}}
.btn-primary {{ background: #FF7A1C; color: #0E2148; }}
.btn-sec {{ background: var(--idsl-bg-elevated); color: var(--idsl-text); border: 1px solid var(--idsl-border); }}
.hero-sym {{ display: flex; justify-content: center; }}
.hero-sym img {{ width: 170px; height: 170px; }}
section {{ margin-top: 54px; }}
.sec-head {{ display: flex; justify-content: space-between; align-items: flex-end; gap: 16px; margin-bottom: 20px; flex-wrap: wrap; }}
.sec-head h2 {{ font-size: 24px; font-weight: 800; letter-spacing: -0.02em; }}
.sec-head p {{ font-size: 14px; color: var(--idsl-text-secondary); }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 18px; }}
.grid-2 {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(380px, 1fr)); gap: 18px; }}
.card {{
  background: var(--idsl-bg-subtle); border: 1px solid var(--idsl-border);
  border-radius: 16px; overflow: hidden; display: flex; flex-direction: column;
}}
.preview {{
  height: 170px; display: flex; align-items: center; justify-content: center; padding: 18px;
  border-bottom: 1px solid var(--idsl-border); background: var(--idsl-bg);
}}
.preview.on-light {{ background: #FFFFFF; }}
.preview.on-dark {{ background: #0E2148; }}
.preview img, .preview video {{ max-width: 100%; max-height: 100%; object-fit: contain; border-radius: 8px; }}
.card-body {{ padding: 16px 18px; flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 10px; }}
.card-title {{ font-size: 15px; font-weight: 800; }}
.card-sub {{ font-size: 13px; color: var(--idsl-text-secondary); }}
.links {{ display: flex; flex-wrap: wrap; gap: 8px; }}
.chip {{
  display: inline-block; padding: 5px 11px; border-radius: 8px; font-size: 12px; font-weight: 700;
  background: var(--idsl-bg-elevated); border: 1px solid var(--idsl-border); color: var(--idsl-text);
}}
.chip:hover {{ border-color: #18A4E0; text-decoration: none; }}
.swatch-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 14px; }}
.swatch {{
  background: var(--idsl-bg-subtle); border: 1px solid var(--idsl-border); border-radius: 14px;
  overflow: hidden; cursor: pointer; transition: transform 160ms ease;
}}
.swatch:hover {{ transform: translateY(-2px); border-color: #18A4E0; }}
.swatch-bar {{ height: 76px; }}
.swatch-in {{ padding: 12px 14px; }}
.swatch-name {{ font-weight: 800; font-size: 14px; }}
.swatch-hex {{ font-family: var(--idsl-font-mono); font-size: 13px; color: var(--idsl-accent-cyan-text); margin-top: 2px; }}
.swatch-role {{ font-size: 12px; color: var(--idsl-text-secondary); margin-top: 4px; }}
.toast {{
  position: fixed; bottom: 22px; right: 22px; background: #0E2148; color: #FFFFFF;
  border: 1px solid #38BDF8; padding: 10px 18px; border-radius: 999px; font-size: 13px; font-weight: 700;
  opacity: 0; pointer-events: none; transition: opacity 200ms ease; z-index: 60;
}}
.toast.show {{ opacity: 1; }}
@media (max-width: 780px) {{ .hero {{ grid-template-columns: 1fr; padding: 30px 24px; }} }}
</style>
</head>
<body>
<div class="topbar">
  <div class="topbar-in">
    <div class="brand-mark">
      <img class="logo-for-light" src="digital/idsl-horizontal-color.svg" alt="IDSL">
      <img class="logo-for-dark" src="digital/idsl-horizontal-on-dark.svg" alt="IDSL">
    </div>
    <nav class="nav">
      <a href="#logos">Logos</a>
      <a href="#colors">Design System</a>
      <a href="#stationery">Stationery</a>
      <a href="#signage">Signage</a>
      <a href="#social">Social Kit</a>
      <a href="#motion">Motion</a>
      <a href="#comms">Decks &amp; Dev</a>
    </nav>
    <button class="theme-btn" id="themeBtn" type="button">☀️ Switch to Light Mode</button>
  </div>
</div>

<div class="wrap">
  <div class="hero">
    <div>
      <div class="kicker">Complete Software Company Brand Kit · Light &amp; Dark Modes</div>
      <h1>{b['fullName']} ({b['shortName']})</h1>
      <p>{b['summary']} Toggle Light / Dark mode in the top-right to preview how the entire identity adapts cleanly across surfaces.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="brand-book/IDSL-Brand-Book.pdf" target="_blank">Open Brand Book (PDF)</a>
        <a class="btn btn-sec" href="presentation.html" target="_blank">Logo Showcase Board</a>
        <a class="btn btn-sec" href="comms-and-dev/company-profile-deck-dark.pdf" target="_blank">Pitch Deck (Dark PDF)</a>
        <a class="btn btn-sec" href="comms-and-dev/company-profile-deck-light.pdf" target="_blank">Pitch Deck (Light PDF)</a>
      </div>
    </div>
    <div class="hero-sym">
      <img class="logo-for-light" src="digital/idsl-symbol-color.svg" alt="IDSL Symbol">
      <img class="logo-for-dark" src="digital/idsl-symbol-on-dark.svg" alt="IDSL Symbol">
    </div>
  </div>

  <!-- LOGOS -->
  <section id="logos">
    <div class="sec-head">
      <div><h2>1. Logo Masters &amp; Web Icons</h2><p>Outlined vector SVGs + high-res transparent PNGs for Light, Dark, and 1-colour print.</p></div>
      <a href="brand-guidelines.md" target="_blank">Read Markdown Guidelines →</a>
    </div>
    <div class="grid">
      <div class="card"><div class="preview on-light"><img src="digital/idsl-horizontal-color.svg" alt=""></div><div class="card-body"><div class="card-title">Horizontal · Light Mode</div><div class="links"><a class="chip" href="digital/idsl-horizontal-color.svg">SVG</a><a class="chip" href="digital/idsl-horizontal-color-2400.png">PNG 2400</a><a class="chip" href="digital/idsl-horizontal-tagline-color.svg">+ Tagline SVG</a></div></div></div>
      <div class="card"><div class="preview on-dark"><img src="digital/idsl-horizontal-on-dark.svg" alt=""></div><div class="card-body"><div class="card-title">Horizontal · Dark Mode</div><div class="links"><a class="chip" href="digital/idsl-horizontal-on-dark.svg">SVG</a><a class="chip" href="digital/idsl-horizontal-on-dark-2400.png">PNG 2400</a><a class="chip" href="digital/idsl-horizontal-tagline-on-dark.svg">+ Tagline SVG</a></div></div></div>
      <div class="card"><div class="preview on-light"><img src="digital/idsl-stacked-tagline-color.svg" alt=""></div><div class="card-body"><div class="card-title">Stacked · Light &amp; Dark</div><div class="links"><a class="chip" href="digital/idsl-stacked-tagline-color.svg">Light SVG</a><a class="chip" href="digital/idsl-stacked-tagline-on-dark.svg">Dark SVG</a><a class="chip" href="digital/idsl-stacked-black.svg">Black SVG</a></div></div></div>
      <div class="card"><div class="preview on-dark"><img src="web/idsl-app-icon-1024.png" alt=""></div><div class="card-body"><div class="card-title">App Icon, Favicon &amp; PWA</div><div class="links"><a class="chip" href="web/favicon.svg">favicon.svg</a><a class="chip" href="web/favicon.ico">favicon.ico</a><a class="chip" href="web/head-snippet.html">HTML snippet</a><a class="chip" href="web/site.webmanifest">manifest</a></div></div></div>
    </div>
  </section>

  <!-- DESIGN SYSTEM -->
  <section id="colors">
    <div class="sec-head">
      <div><h2>2. Design System, Colours &amp; Patterns (Light + Dark)</h2><p>Click any colour swatch to copy its HEX code. Drop tokens directly into CSS or Tailwind.</p></div>
      <div class="links">
        <a class="chip" href="design-system/tokens.css">tokens.css</a>
        <a class="chip" href="design-system/tokens.json">tokens.json</a>
        <a class="chip" href="design-system/tailwind.theme.css">Tailwind v4</a>
        <a class="chip" href="design-system/tailwind.config.brand.js">Tailwind v3</a>
      </div>
    </div>
    <div class="swatch-grid">
      <div class="swatch" data-hex="#0E2148"><div class="swatch-bar" style="background:#0E2148"></div><div class="swatch-in"><div class="swatch-name">Deep Navy</div><div class="swatch-hex">#0E2148</div><div class="swatch-role">Primary anchor &amp; dark surface</div></div></div>
      <div class="swatch" data-hex="#18A4E0"><div class="swatch-bar" style="background:#18A4E0"></div><div class="swatch-in"><div class="swatch-name">Cyan-Sky</div><div class="swatch-hex">#18A4E0</div><div class="swatch-role">Partner hook &amp; accents</div></div></div>
      <div class="swatch" data-hex="#FF7A1C"><div class="swatch-bar" style="background:#FF7A1C"></div><div class="swatch-in"><div class="swatch-name">Warm Orange</div><div class="swatch-hex">#FF7A1C</div><div class="swatch-role">Spark-S &amp; primary CTA</div></div></div>
      <div class="swatch" data-hex="#475569"><div class="swatch-bar" style="background:#475569"></div><div class="swatch-in"><div class="swatch-name">Cool Slate</div><div class="swatch-hex">#475569</div><div class="swatch-role">Secondary copy on light</div></div></div>
      <div class="swatch" data-hex="#081226"><div class="swatch-bar" style="background:#081226"></div><div class="swatch-in"><div class="swatch-name">Dark Canvas</div><div class="swatch-hex">#081226</div><div class="swatch-role">Dark-mode page canvas</div></div></div>
      <div class="swatch" data-hex="#38BDF8"><div class="swatch-bar" style="background:#38BDF8"></div><div class="swatch-in"><div class="swatch-name">Bright Cyan Text</div><div class="swatch-hex">#38BDF8</div><div class="swatch-role">WCAG AA text on dark</div></div></div>
      <div class="swatch" data-hex="#0369A1"><div class="swatch-bar" style="background:#0369A1"></div><div class="swatch-in"><div class="swatch-name">Deep Cyan Text</div><div class="swatch-hex">#0369A1</div><div class="swatch-role">WCAG AA text on light</div></div></div>
      <div class="swatch" data-hex="#C2410C"><div class="swatch-bar" style="background:#C2410C"></div><div class="swatch-in"><div class="swatch-name">Deep Orange Text</div><div class="swatch-hex">#C2410C</div><div class="swatch-role">WCAG AA accent on light</div></div></div>
    </div>
    <div class="grid-2" style="margin-top:18px;">
      <div class="card"><div class="preview"><img src="design-system/palette-light.png" alt=""></div><div class="card-body"><div class="card-title">Light Mode Palette &amp; Contrast Sheet</div><div class="links"><a class="chip" href="design-system/palette-light.png">PNG</a><a class="chip" href="design-system/patterns/idsl-pattern-orbit-light.svg">Orbit Pattern</a><a class="chip" href="design-system/patterns/idsl-pattern-spark-grid-light.svg">Spark Grid</a></div></div></div>
      <div class="card"><div class="preview"><img src="design-system/palette-dark.png" alt=""></div><div class="card-body"><div class="card-title">Dark Mode Palette &amp; Contrast Sheet</div><div class="links"><a class="chip" href="design-system/palette-dark.png">PNG</a><a class="chip" href="design-system/patterns/idsl-pattern-orbit-dark.svg">Orbit Pattern</a><a class="chip" href="design-system/patterns/idsl-pattern-spark-grid-dark.svg">Spark Grid</a></div></div></div>
    </div>
  </section>

  <!-- STATIONERY -->
  <section id="stationery">
    <div class="sec-head"><div><h2>3. Corporate Stationery &amp; Print Templates</h2><p>Print-ready PDFs + editable HTML templates for daily Bangladeshi software operations.</p></div></div>
    <div class="grid">
      <div class="card"><div class="preview on-dark"><img src="stationery/business-card-dark-preview.png" alt=""></div><div class="card-body"><div class="card-title">Business Cards (85×55 mm)</div><div class="links"><a class="chip" href="stationery/business-card-dark.pdf">Dark PDF</a><a class="chip" href="stationery/business-card-light.pdf">Light PDF</a><a class="chip" href="stationery/business-card-dark.html">Edit HTML</a></div></div></div>
      <div class="card"><div class="preview on-light"><img src="stationery/official-stamp-navy-1024.png" alt=""></div><div class="card-body"><div class="card-title">Official Rubber Stamp / Seal</div><div class="links"><a class="chip" href="stationery/official-stamp-navy.svg">Navy SVG</a><a class="chip" href="stationery/official-stamp-black.svg">Black SVG</a><a class="chip" href="stationery/official-stamp-white.svg">White SVG</a></div></div></div>
      <div class="card"><div class="card-body"><div class="card-title">Letterhead &amp; Office Writing Pad (A4)</div><div class="card-sub">Official correspondence + ruled client meeting pad with Dhaka footer.</div><div class="links"><a class="chip" href="stationery/letterhead-a4.pdf">Letterhead PDF</a><a class="chip" href="stationery/letterhead-a4.html">Edit HTML</a><a class="chip" href="stationery/office-pad-a4.pdf">Office Pad PDF</a></div></div></div>
      <div class="card"><div class="card-body"><div class="card-title">Interactive Invoice (BDT ৳) &amp; Proposals</div><div class="card-sub">Editable HTML invoice with Light/Dark screen toggle + ink-safe A4 PDF print.</div><div class="links"><a class="chip" href="stationery/invoice-template.html">Interactive Invoice</a><a class="chip" href="stationery/invoice-template.pdf">Invoice PDF</a><a class="chip" href="stationery/proposal-cover-dark.pdf">Proposal Dark</a><a class="chip" href="stationery/proposal-cover-light.pdf">Proposal Light</a></div></div></div>
      <div class="card"><div class="card-body"><div class="card-title">Employee ID Badges (CR80)</div><div class="card-sub">Front + back vertical staff badges in Light &amp; Dark editions.</div><div class="links"><a class="chip" href="stationery/id-card-badge-dark.pdf">Dark PDF</a><a class="chip" href="stationery/id-card-badge-light.pdf">Light PDF</a></div></div></div>
      <div class="card"><div class="card-body"><div class="card-title">DL Corporate Envelopes (220×110 mm)</div><div class="card-sub">Standard white and Deep Navy executive envelopes.</div><div class="links"><a class="chip" href="stationery/envelope-dl-light.pdf">Light PDF</a><a class="chip" href="stationery/envelope-dl-dark.pdf">Dark PDF</a></div></div></div>
    </div>
  </section>

  <!-- SIGNAGE -->
  <section id="signage">
    <div class="sec-head"><div><h2>4. Office Signage &amp; Event Banners (Dark + Light)</h2><p>Outdoor fascia boards, reception wall plaques, and 800×2000 mm roll-up standees.</p></div></div>
    <div class="grid">
      <div class="card"><div class="preview on-dark"><img src="signage/office-signboard-dark.png" alt=""></div><div class="card-body"><div class="card-title">Office Fascia Signboard (10:3)</div><div class="links"><a class="chip" href="signage/office-signboard-dark.pdf">Dark PDF</a><a class="chip" href="signage/office-signboard-light.pdf">Light PDF</a><a class="chip" href="signage/office-signboard-dark.png">Dark PNG</a><a class="chip" href="signage/office-signboard-light.png">Light PNG</a></div></div></div>
      <div class="card"><div class="preview on-dark"><img src="signage/reception-plaque-dark.png" alt=""></div><div class="card-body"><div class="card-title">Reception Wall Plaque (2:1)</div><div class="links"><a class="chip" href="signage/reception-plaque-dark.pdf">Dark PDF</a><a class="chip" href="signage/reception-plaque-light.pdf">Light PDF</a><a class="chip" href="signage/reception-plaque-light.png">Light PNG</a></div></div></div>
      <div class="card"><div class="preview on-dark"><img src="signage/rollup-banner-dark.png" alt=""></div><div class="card-body"><div class="card-title">Event Roll-Up Standee (800×2000)</div><div class="links"><a class="chip" href="signage/rollup-banner-dark.pdf">Dark PDF</a><a class="chip" href="signage/rollup-banner-light.pdf">Light PDF</a><a class="chip" href="signage/rollup-banner-light.png">Light PNG</a></div></div></div>
    </div>
  </section>

  <!-- SOCIAL KIT -->
  <section id="social">
    <div class="sec-head"><div><h2>5. Complete Social Media &amp; Meeting Kit (Dark + Light)</h2><p>Banners, OG share cards, post/story/thumbnail templates, and Zoom/Meet backgrounds.</p></div></div>
    <div class="grid">
      <div class="card"><div class="preview"><img class="mode-img" data-dark="social/youtube-banner-dark-2560x1440.png" data-light="social/youtube-banner-light-2560x1440.png" src="social/youtube-banner-dark-2560x1440.png" alt=""></div><div class="card-body"><div class="card-title">YouTube Channel Banner</div><div class="links"><a class="chip" href="social/youtube-banner-dark-2560x1440.png">Dark</a><a class="chip" href="social/youtube-banner-light-2560x1440.png">Light</a></div></div></div>
      <div class="card"><div class="preview"><img class="mode-img" data-dark="social/x-twitter-header-dark-1500x500.png" data-light="social/x-twitter-header-light-1500x500.png" src="social/x-twitter-header-dark-1500x500.png" alt=""></div><div class="card-body"><div class="card-title">X / Twitter Header</div><div class="links"><a class="chip" href="social/x-twitter-header-dark-1500x500.png">Dark</a><a class="chip" href="social/x-twitter-header-light-1500x500.png">Light</a></div></div></div>
      <div class="card"><div class="preview"><img class="mode-img" data-dark="social/github-org-banner-dark-1280x640.png" data-light="social/github-org-banner-light-1280x640.png" src="social/github-org-banner-dark-1280x640.png" alt=""></div><div class="card-body"><div class="card-title">GitHub Social Preview</div><div class="links"><a class="chip" href="social/github-org-banner-dark-1280x640.png">Dark</a><a class="chip" href="social/github-org-banner-light-1280x640.png">Light</a></div></div></div>
      <div class="card"><div class="preview"><img class="mode-img" data-dark="social/og-image-dark-1200x630.png" data-light="social/og-image-light-1200x630.png" src="social/og-image-dark-1200x630.png" alt=""></div><div class="card-body"><div class="card-title">Website OG Link Card</div><div class="links"><a class="chip" href="social/og-image-dark-1200x630.png">Dark</a><a class="chip" href="social/og-image-light-1200x630.png">Light</a></div></div></div>
      <div class="card"><div class="preview"><img class="mode-img" data-dark="social/post-announcement-dark-1080x1080.png" data-light="social/post-announcement-light-1080x1080.png" src="social/post-announcement-dark-1080x1080.png" alt=""></div><div class="card-body"><div class="card-title">Announcement Post (1:1)</div><div class="links"><a class="chip" href="social/post-announcement-dark-1080x1080.png">Dark</a><a class="chip" href="social/post-announcement-light-1080x1080.png">Light</a></div></div></div>
      <div class="card"><div class="preview"><img class="mode-img" data-dark="social/post-hiring-dark-1080x1080.png" data-light="social/post-hiring-light-1080x1080.png" src="social/post-hiring-dark-1080x1080.png" alt=""></div><div class="card-body"><div class="card-title">We’re Hiring Post (1:1)</div><div class="links"><a class="chip" href="social/post-hiring-dark-1080x1080.png">Dark</a><a class="chip" href="social/post-hiring-light-1080x1080.png">Light</a></div></div></div>
      <div class="card"><div class="preview"><img class="mode-img" data-dark="social/youtube-thumbnail-dark-1280x720.png" data-light="social/youtube-thumbnail-light-1280x720.png" src="social/youtube-thumbnail-dark-1280x720.png" alt=""></div><div class="card-body"><div class="card-title">YouTube Thumbnail (16:9)</div><div class="links"><a class="chip" href="social/youtube-thumbnail-dark-1280x720.png">Dark</a><a class="chip" href="social/youtube-thumbnail-light-1280x720.png">Light</a></div></div></div>
      <div class="card"><div class="preview"><img class="mode-img" data-dark="social/meeting-bg-dark-1920x1080.png" data-light="social/meeting-bg-light-1920x1080.png" src="social/meeting-bg-dark-1920x1080.png" alt=""></div><div class="card-body"><div class="card-title">Zoom / Meet Background</div><div class="links"><a class="chip" href="social/meeting-bg-dark-1920x1080.png">Dark</a><a class="chip" href="social/meeting-bg-light-1920x1080.png">Light</a></div></div></div>
    </div>
  </section>

  <!-- MOTION -->
  <section id="motion">
    <div class="sec-head"><div><h2>6. Motion Identity &amp; Social Videos</h2><p>Upload-ready MP4s, looping GIF, and CSS-animated vector symbol.</p></div></div>
    <div class="grid">
      <div class="card"><div class="preview on-dark"><video src="motion/idsl-youtube-intro-16x9.mp4" muted loop autoplay playsinline></video></div><div class="card-body"><div class="card-title">YouTube Intro Sting (16:9)</div><div class="links"><a class="chip" href="motion/idsl-youtube-intro-16x9.mp4">MP4 · 6s</a></div></div></div>
      <div class="card"><div class="preview on-dark"><video src="motion/idsl-reels-shorts-9x16.mp4" muted loop autoplay playsinline></video></div><div class="card-body"><div class="card-title">Reels / Shorts Opener (9:16)</div><div class="links"><a class="chip" href="motion/idsl-reels-shorts-9x16.mp4">MP4 · 8s</a></div></div></div>
      <div class="card"><div class="preview on-light"><video src="motion/idsl-social-square-1x1.mp4" muted loop autoplay playsinline></video></div><div class="card-body"><div class="card-title">Light → Dark Brand Flip (1:1)</div><div class="links"><a class="chip" href="motion/idsl-social-square-1x1.mp4">MP4 · 6s</a></div></div></div>
      <div class="card"><div class="preview on-dark"><video src="motion/idsl-linkedin-twitter-promo-16x9.mp4" muted loop autoplay playsinline></video></div><div class="card-body"><div class="card-title">LinkedIn / X Showcase (16:9)</div><div class="links"><a class="chip" href="motion/idsl-linkedin-twitter-promo-16x9.mp4">MP4 · 10s</a></div></div></div>
      <div class="card"><div class="preview on-dark"><img src="motion/idsl-symbol-loop.gif" alt=""></div><div class="card-body"><div class="card-title">Seamless Symbol Loop</div><div class="links"><a class="chip" href="motion/idsl-symbol-loop-1x1.mp4">MP4 · 4s</a><a class="chip" href="motion/idsl-symbol-loop.gif">GIF</a><a class="chip" href="motion/idsl-symbol-motion.svg">Web SVG</a></div></div></div>
    </div>
  </section>

  <!-- COMMS & DEV -->
  <section id="comms">
    <div class="sec-head"><div><h2>7. Pitch Decks, Emails &amp; GitHub Developer Pack</h2><p>Everything needed for client pitches, daily email, transactional apps, and open-source repos.</p></div></div>
    <div class="grid">
      <div class="card"><div class="card-body"><div class="card-title">Company Profile Pitch Deck (8 Slides)</div><div class="card-sub">Full 16:9 presentation in both Dark &amp; Light themes.</div><div class="links"><a class="chip" href="comms-and-dev/company-profile-deck-dark.pdf">Dark PDF</a><a class="chip" href="comms-and-dev/company-profile-deck-light.pdf">Light PDF</a><a class="chip" href="comms-and-dev/company-profile-deck-dark.html">Dark HTML</a><a class="chip" href="comms-and-dev/company-profile-deck-light.html">Light HTML</a></div></div></div>
      <div class="card"><div class="card-body"><div class="card-title">HTML Email Signatures</div><div class="card-sub">Copy-paste inline-styled signatures for Gmail, Outlook &amp; Apple Mail.</div><div class="links"><a class="chip" href="comms-and-dev/email-signature-light.html">Light Signature</a><a class="chip" href="comms-and-dev/email-signature-dark.html">Dark Signature</a></div></div></div>
      <div class="card"><div class="card-body"><div class="card-title">Dual-Mode Transactional Email</div><div class="card-sub">Responsive HTML email with automatic Dark &amp; Light mode adaptation.</div><div class="links"><a class="chip" href="comms-and-dev/email-transactional-template.html">Open Template</a></div></div></div>
      <div class="card"><div class="preview"><img class="mode-img" data-dark="comms-and-dev/github-readme-header-dark.svg" data-light="comms-and-dev/github-readme-header-light.svg" src="comms-and-dev/github-readme-header-dark.svg" alt=""></div><div class="card-body"><div class="card-title">GitHub Adaptive README Headers</div><div class="links"><a class="chip" href="comms-and-dev/github-readme-header-dark.svg">Dark SVG</a><a class="chip" href="comms-and-dev/github-readme-header-light.svg">Light SVG</a><a class="chip" href="comms-and-dev/github-profile-readme-snippet.md">Markdown</a></div></div></div>
    </div>
  </section>
</div>

<div class="toast" id="toast">Copied!</div>
<script>
const root = document.documentElement;
const btn = document.getElementById('themeBtn');
function applyTheme(theme) {{
  root.setAttribute('data-theme', theme);
  btn.textContent = theme === 'dark' ? '☀️ Switch to Light Mode' : '🌙 Switch to Dark Mode';
  document.querySelectorAll('.mode-img').forEach(img => {{
    img.src = img.getAttribute(theme === 'dark' ? 'data-dark' : 'data-light');
  }});
}}
btn.addEventListener('click', () => {{
  applyTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
}});
applyTheme(window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');

const toast = document.getElementById('toast');
let tTimer;
document.querySelectorAll('.swatch').forEach(el => {{
  el.addEventListener('click', () => {{
    const hx = el.getAttribute('data-hex');
    navigator.clipboard?.writeText(hx);
    toast.textContent = `Copied ${{hx}}`;
    toast.classList.add('show');
    clearTimeout(tTimer);
    tTimer = setTimeout(() => toast.classList.remove('show'), 1600);
  }});
}});
</script>
</body>
</html>"""

    p_portal = BRAND_KIT / "index.html"
    p_portal.write_text(portal_html, encoding="utf-8")
    generated.append(p_portal)

    return generated


if __name__ == "__main__":
    files = build_brand_book_and_portal()
    print(f"Generated {len(files)} brand-book & portal files.")
