"""Generate IDSL Print & Corporate Stationery in Light & Dark modes (HTML, SVG, PNG, print-ready PDF)."""
from __future__ import annotations

from pathlib import Path
import cairosvg

from common import (
    BRAND_KIT,
    PRIVATE_OUTPUTS,
    font_face_css,
    load_config,
    render_html_to_pdf,
    render_html_to_png,
    svg_data_uri,
    svg_inner_and_viewbox,
)


def build_stationery(private: bool = False) -> list[Path]:
    cfg = load_config(include_private=private)
    out = (PRIVATE_OUTPUTS if private else BRAND_KIT) / "stationery"
    out.mkdir(parents=True, exist_ok=True)
    generated: list[Path] = []

    b = cfg["brand"]
    c = cfg["contact"]
    p = cfg["samplePerson"]
    pay = cfg["payment"]
    bank = pay["bank"]
    tin_inline = f" · TIN: {b['tin']}" if b.get("tin") else ""
    tin_line = f"TIN: <strong>{b['tin']}</strong><br>" if b.get("tin") else ""
    if pay.get("redacted"):
        pay_body = (
            "<strong>Bank Transfer:</strong> Commercial bank account &amp; routing details provided upon invoice confirmation.<br>"
            f"<strong>MFS ({pay['mfsProviders']}):</strong> Payment number shared directly on client confirmation.<br>"
            "<strong>Note:</strong> Please reference invoice <strong>INV-2026-0042</strong> on transfer."
        )
    else:
        pay_body = (
            f"<strong>Bank:</strong> {bank['bankName']} · <strong>A/C Name:</strong> {bank['accountName']}<br>"
            f"<strong>A/C No:</strong> {bank['accountNumber']} · <strong>Routing:</strong> {bank['routingNumber']}<br>"
            f"<strong>Branch:</strong> {bank['branchName']} ({bank['branchDistrict']})<br>"
            f"<strong>{pay['mfsProviders']}:</strong> {pay['mfsNumber']}<br>"
            "<strong>Note:</strong> Reference invoice <strong>INV-2026-0042</strong> on transfer."
        )

    logo_h_color = svg_data_uri("idsl-horizontal-color.svg")
    logo_h_dark = svg_data_uri("idsl-horizontal-on-dark.svg")
    logo_s_color = svg_data_uri("idsl-stacked-tagline-color.svg")
    logo_s_dark = svg_data_uri("idsl-stacked-tagline-on-dark.svg")
    sym_color = svg_data_uri("idsl-symbol-color.svg")
    sym_dark = svg_data_uri("idsl-symbol-on-dark.svg")

    ff = font_face_css(relative_to=out)

    # ------------------------------------------------------------------
    # 1. Business Cards (85x55 mm + 3mm bleed = 91x61 mm print-ready, Light & Dark editions)
    # ------------------------------------------------------------------
    for mode in ("dark", "light"):
        is_dark = mode == "dark"
        # Front: hero identity side; Back: contact details side
        f_bg = "#0E2148" if is_dark else "#FFFFFF"
        f_border = "#1D366B" if is_dark else "#D8E1EC"
        f_logo = logo_s_dark if is_dark else logo_s_color
        f_accent = "#38BDF8" if is_dark else "#0369A1"

        b_bg = "#081226" if is_dark else "#FFFFFF"
        b_ink = "#F8FAFC" if is_dark else "#0E2148"
        b_sub = "#CBD5E1" if is_dark else "#475569"
        b_logo = logo_h_dark if is_dark else logo_h_color
        b_line = "#243F78" if is_dark else "#E2E8F0"
        b_accent = "#38BDF8" if is_dark else "#0369A1"
        b_orange = "#FF8F3F" if is_dark else "#FF7A1C"

        bc_html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>IDSL Business Card ({mode.title()} Edition)</title>
<style>
{ff}
@page {{ size: 85mm 55mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; background: #1e293b; }}
.card {{
  width: 85mm; height: 55mm; position: relative; overflow: hidden;
  page-break-after: always; break-after: page;
}}
.card:last-child {{ page-break-after: auto; break-after: auto; }}
.front {{
  background: {f_bg};
  display: flex; flex-direction: column; align-items: center; justify-content: center;
}}
.front::before {{
  content: ''; position: absolute; right: -22mm; top: -22mm; width: 52mm; height: 52mm;
  border-radius: 50%; border: 3.2mm solid rgba(24,164,224,{'0.14' if is_dark else '0.10'});
}}
.front::after {{
  content: ''; position: absolute; left: 0; bottom: 0; width: 100%; height: 2mm;
  background: linear-gradient(90deg, #0E2148 0%, #18A4E0 65%, #FF7A1C 100%);
}}
.front img {{ height: 29mm; position: relative; z-index: 1; }}
.front .url {{
  position: absolute; bottom: 4.5mm; font-size: 7.2pt; font-weight: 700;
  letter-spacing: 0.14em; text-transform: uppercase; color: {f_accent};
}}
.back {{
  background: {b_bg}; color: {b_ink};
  padding: 6mm 7mm 5.5mm 7mm;
  display: flex; flex-direction: column; justify-content: space-between;
}}
.back::before {{
  content: ''; position: absolute; left: 0; top: 0; bottom: 0; width: 2.2mm;
  background: linear-gradient(180deg, #18A4E0 0%, #FF7A1C 100%);
}}
.b-top {{ display: flex; justify-content: space-between; align-items: flex-start; padding-left: 1.5mm; }}
.b-top img {{ height: 8.5mm; }}
.b-tag {{ font-size: 6.5pt; font-weight: 700; color: {b_accent}; text-transform: uppercase; letter-spacing: 0.08em; }}
.person {{ padding-left: 1.5mm; margin-top: 2mm; }}
.person .name {{ font-size: 12pt; font-weight: 800; letter-spacing: -0.02em; }}
.person .role {{ font-size: 7.5pt; font-weight: 600; color: {b_orange}; margin-top: 0.6mm; }}
.meta {{
  padding-left: 1.5mm; padding-top: 2.5mm; border-top: 0.25mm solid {b_line};
  display: grid; grid-template-columns: 1.7fr 1fr; gap: 1.4mm 4mm;
  font-size: 6.5pt; color: {b_sub}; line-height: 1.4;
}}
.meta b {{ color: {b_ink}; font-weight: 700; margin-right: 1mm; }}
.addr {{ grid-column: 1 / -1; color: {b_sub}; opacity: 0.9; }}
</style>
</head>
<body>
  <div class="card front">
    <img src="{f_logo}" alt="IDSL">
    <div class="url">{c['websiteDisplay']}</div>
  </div>
  <div class="card back">
    <div class="b-top">
      <img src="{b_logo}" alt="IDSL">
      <div class="b-tag">Software · Automation · IT</div>
    </div>
    <div class="person">
      <div class="name">{p['name']}</div>
      <div class="role">{p['role']}</div>
    </div>
    <div class="meta">
      <div class="addr"><b>E</b> {p['email']}</div>
      <div><b>M / WA Business</b> {p['phone']}</div>
      <div><b>W</b> {c['websiteDisplay']}</div>
      <div class="addr">{b['location']}</div>
    </div>
  </div>
</body>
</html>"""
        p_html = out / f"business-card-{mode}.html"
        p_pdf = out / f"business-card-{mode}.pdf"
        p_html.write_text(bc_html, encoding="utf-8")
        render_html_to_pdf(p_html, p_pdf)
        generated.extend([p_html, p_pdf])

        # Also export a crisp 1600x900 side-by-side showcase PNG of front + back
        showcase_html = f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  width: 1600px; height: 900px; background: {'#050B18' if is_dark else '#E8EEF5'};
  font-family: 'Manrope', sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 36px;
}}
.hdr {{ font-size: 16px; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: {'#38BDF8' if is_dark else '#0E2148'}; }}
.pair {{ display: flex; gap: 48px; align-items: center; }}
.card {{
  width: 680px; height: 440px; border-radius: 18px; position: relative; overflow: hidden;
  box-shadow: 0 28px 60px rgba(0,0,0,{'0.55' if is_dark else '0.16'});
  border: 1px solid {f_border};
}}
.front {{ background: {f_bg}; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
.front::before {{
  content: ''; position: absolute; right: -160px; top: -160px; width: 400px; height: 400px;
  border-radius: 50%; border: 26px solid rgba(24,164,224,{'0.14' if is_dark else '0.10'});
}}
.front::after {{
  content: ''; position: absolute; left: 0; bottom: 0; width: 100%; height: 14px;
  background: linear-gradient(90deg, #0E2148 0%, #18A4E0 65%, #FF7A1C 100%);
}}
.front img {{ height: 230px; position: relative; z-index: 1; }}
.front .url {{ position: absolute; bottom: 36px; font-size: 16px; font-weight: 700; letter-spacing: 0.16em; text-transform: uppercase; color: {f_accent}; }}
.back {{ background: {b_bg}; color: {b_ink}; padding: 48px 54px 44px 58px; display: flex; flex-direction: column; justify-content: space-between; }}
.back::before {{ content: ''; position: absolute; left: 0; top: 0; bottom: 0; width: 16px; background: linear-gradient(180deg, #18A4E0 0%, #FF7A1C 100%); }}
.b-top {{ display: flex; justify-content: space-between; align-items: center; }}
.b-top img {{ height: 64px; }}
.b-tag {{ font-size: 14px; font-weight: 700; color: {b_accent}; text-transform: uppercase; letter-spacing: 0.1em; }}
.person .name {{ font-size: 36px; font-weight: 800; letter-spacing: -0.02em; }}
.person .role {{ font-size: 19px; font-weight: 600; color: {b_orange}; margin-top: 4px; }}
.meta {{ padding-top: 20px; border-top: 1px solid {b_line}; display: grid; grid-template-columns: 1.75fr 1fr; gap: 10px 24px; font-size: 15.5px; color: {b_sub}; }}
.meta b {{ color: {b_ink}; margin-right: 6px; }}
.addr {{ grid-column: 1 / -1; }}
</style></head><body>
  <div class="hdr">IDSL Business Card · {mode.title()} Edition (85 × 55 mm)</div>
  <div class="pair">
    <div class="card front"><img src="{f_logo}" alt="IDSL"><div class="url">{c['websiteDisplay']}</div></div>
    <div class="card back">
      <div class="b-top"><img src="{b_logo}" alt="IDSL"><div class="b-tag">Software · Automation · IT</div></div>
      <div class="person"><div class="name">{p['name']}</div><div class="role">{p['role']}</div></div>
      <div class="meta">
        <div class="addr"><b>E</b> {p['email']}</div>
        <div><b>M / WA Business</b> {p['phone']}</div><div><b>W</b> {c['websiteDisplay']}</div>
        <div class="addr">{b['location']}</div>
      </div>
    </div>
  </div>
</body></html>"""
        p_png = out / f"business-card-{mode}-preview.png"
        render_html_to_png(showcase_html, p_png, 1600, 900)
        generated.append(p_png)

    # ------------------------------------------------------------------
    # 2. Official Letterhead (A4 Print-Ready)
    # ------------------------------------------------------------------
    lh_html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>IDSL Official Letterhead (A4)</title>
<style>
{ff}
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; color: #0E2148; background: #FFFFFF; }}
.page {{
  width: 210mm; height: 297mm; position: relative; overflow: hidden;
  padding: 16mm 18mm 18mm 18mm; display: flex; flex-direction: column; justify-content: space-between;
}}
.top-bar {{ position: absolute; top: 0; left: 0; right: 0; height: 3.5mm; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 70%, #FF7A1C 100%); }}
.watermark {{ position: absolute; right: -24mm; bottom: 26mm; width: 96mm; opacity: 0.045; pointer-events: none; }}
header {{
  display: flex; justify-content: space-between; align-items: center;
  padding-bottom: 6mm; border-bottom: 0.4mm solid #D8E1EC;
}}
header img {{ height: 15mm; }}
.hdr-meta {{ text-align: right; font-size: 8.5pt; color: #475569; line-height: 1.55; }}
.hdr-meta strong {{ color: #0E2148; font-weight: 700; }}
main {{ flex: 1; padding: 12mm 0; font-size: 10.5pt; line-height: 1.7; color: #1E293B; }}
.ref-row {{ display: flex; justify-content: space-between; font-size: 9pt; color: #475569; margin-bottom: 10mm; }}
.subject {{ font-size: 12pt; font-weight: 800; color: #0E2148; margin: 6mm 0; }}
p {{ margin-bottom: 4.5mm; }}
.sig-block {{ margin-top: 14mm; }}
.sig-line {{ width: 52mm; border-top: 0.4mm solid #0E2148; padding-top: 2mm; margin-top: 14mm; }}
.sig-name {{ font-weight: 800; font-size: 10.5pt; color: #0E2148; }}
.sig-role {{ font-size: 9pt; color: #475569; }}
footer {{
  border-top: 0.4mm solid #D8E1EC; padding-top: 4.5mm;
  display: flex; justify-content: space-between; align-items: center;
  font-size: 8pt; color: #64748B;
}}
footer .tag {{ color: #0369A1; font-weight: 700; }}
</style>
</head>
<body>
  <div class="page">
    <div class="top-bar"></div>
    <img class="watermark" src="{sym_color}" alt="">
    <header>
      <img src="{logo_h_color}" alt="IDSL">
      <div class="hdr-meta">
        <strong>{b['fullName']}</strong>{tin_inline}<br>
        {b['location']}<br>
        {c['phoneWhatsApp']}<br>
        {c['email']}
      </div>
    </header>
    <main>
      <div class="ref-row">
        <div><strong>Ref:</strong> IDSL/2026/001</div>
        <div><strong>Date:</strong> DD Month YYYY</div>
      </div>
      <p><strong>To:</strong><br>Recipient Name / Organization<br>Address Line, Dhaka, Bangladesh</p>
      <div class="subject">Subject: Official Correspondence / Project Engagement Confirmation</div>
      <p>Dear Sir / Madam,</p>
      <p>This official letterhead template is ready for client proposals, formal agreements, government filings, and day-to-day company correspondence from <strong>Isaac Digital Solution Lab (IDSL)</strong>. Edit the text directly in this HTML file and press <em>Print → Save as PDF</em> for crisp vector output.</p>
      <p>At IDSL, we partner with growing businesses to build reliable websites, custom software, and practical automation backed by hands-on engineering support.</p>
      <div class="sig-block">
        <p>Warm regards,</p>
        <div class="sig-line">
          <div class="sig-name">{p['name']}</div>
          <div class="sig-role">{p['role']} · {b['fullName']}</div>
        </div>
      </div>
    </main>
    <footer>
      <div>{b['fullName']} · {b['location']}</div>
      <div class="tag">{b['tagline']}</div>
    </footer>
  </div>
</body>
</html>"""
    p_lh_html = out / "letterhead-a4.html"
    p_lh_pdf = out / "letterhead-a4.pdf"
    p_lh_html.write_text(lh_html, encoding="utf-8")
    render_html_to_pdf(p_lh_html, p_lh_pdf)
    generated.extend([p_lh_html, p_lh_pdf])

    # ------------------------------------------------------------------
    # 3. Office Writing Pad (A4 Print-Ready — clean ruled meeting/notes pad)
    # ------------------------------------------------------------------
    lines_html = "".join('<div class="rule"></div>' for _ in range(25))
    pad_html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>IDSL Office Pad (A4)</title>
<style>
{ff}
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; background: #FFFFFF; color: #0E2148; }}
.page {{
  width: 210mm; height: 297mm; position: relative; overflow: hidden;
  padding: 14mm 16mm 14mm 16mm; display: flex; flex-direction: column; justify-content: space-between;
}}
.top-bar {{ position: absolute; top: 0; left: 0; right: 0; height: 3mm; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 72%, #FF7A1C 100%); }}
.watermark {{ position: absolute; right: 14mm; bottom: 20mm; width: 42mm; opacity: 0.055; }}
header {{ display: flex; justify-content: space-between; align-items: flex-end; padding-bottom: 4mm; border-bottom: 0.5mm solid #0E2148; }}
header img {{ height: 12mm; }}
.fields {{ display: flex; gap: 10mm; font-size: 8.5pt; color: #64748B; font-weight: 600; }}
.field-line {{ display: inline-block; width: 34mm; border-bottom: 0.3mm solid #94A3B8; margin-left: 2mm; }}
.rules {{ flex: 1; display: flex; flex-direction: column; justify-content: space-between; padding: 6mm 0 8mm; }}
.rule {{ border-bottom: 0.25mm solid #E2E8F0; height: 8.5mm; }}
footer {{ display: flex; justify-content: space-between; font-size: 7.8pt; color: #64748B; border-top: 0.3mm solid #D8E1EC; padding-top: 3mm; }}
footer b {{ color: #0E2148; }}
</style>
</head>
<body>
  <div class="page">
    <div class="top-bar"></div>
    <img class="watermark" src="{sym_color}" alt="">
    <header>
      <img src="{logo_h_color}" alt="IDSL">
      <div class="fields">
        <div>PROJECT:<span class="field-line" style="width:46mm"></span></div>
        <div>DATE:<span class="field-line" style="width:26mm"></span></div>
      </div>
    </header>
    <div class="rules">{lines_html}</div>
    <footer>
      <div><b>{b['fullName']}</b> · {b['location']}</div>
      <div>{c['email']} · {c['websiteDisplay']}</div>
    </footer>
  </div>
</body>
</html>"""
    p_pad_html = out / "office-pad-a4.html"
    p_pad_pdf = out / "office-pad-a4.pdf"
    p_pad_html.write_text(pad_html, encoding="utf-8")
    render_html_to_pdf(p_pad_html, p_pad_pdf)
    generated.extend([p_pad_html, p_pad_pdf])

    # ------------------------------------------------------------------
    # 4. Interactive Invoice Template (A4 Print-Ready + Screen Dark/Light Toggle)
    # ------------------------------------------------------------------
    inv_html = f"""<!doctype html>
<html data-theme="light">
<head>
<meta charset="utf-8">
<title>IDSL Invoice Template (A4)</title>
<style>
{ff}
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
:root {{
  --bg: #FFFFFF; --subtle: #F7F8FA; --border: #D8E1EC; --ink: #0E2148; --sub: #475569; --accent: #0369A1;
}}
[data-theme="dark"] {{
  --bg: #081226; --subtle: #0E2148; --border: #243F78; --ink: #F8FAFC; --sub: #CBD5E1; --accent: #38BDF8;
}}
@media print {{
  html, [data-theme="dark"] {{
    --bg: #FFFFFF !important; --subtle: #F7F8FA !important; --border: #D8E1EC !important;
    --ink: #0E2148 !important; --sub: #475569 !important; --accent: #0369A1 !important;
  }}
  .toolbar {{ display: none !important; }}
  .logo-dark {{ display: none !important; }}
  .logo-light {{ display: inline-block !important; }}
}}
body {{ font-family: 'Manrope', sans-serif; background: var(--bg); color: var(--ink); }}
.toolbar {{
  position: fixed; top: 14px; right: 14px; z-index: 20; display: flex; gap: 8px;
  background: #0E2148; padding: 8px 12px; border-radius: 999px; box-shadow: 0 8px 24px rgba(0,0,0,0.25);
}}
.toolbar button {{
  border: 0; background: #18A4E0; color: #fff; font: 700 12px 'Manrope', sans-serif;
  padding: 6px 14px; border-radius: 999px; cursor: pointer;
}}
.toolbar button.sec {{ background: rgba(255,255,255,0.14); }}
.page {{
  width: 210mm; height: 297mm; margin: 0 auto; position: relative; overflow: hidden;
  padding: 13mm 16mm 12mm 16mm; display: flex; flex-direction: column; justify-content: space-between;
  background: var(--bg);
}}
.top-bar {{ position: absolute; top: 0; left: 0; right: 0; height: 4mm; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 70%, #FF7A1C 100%); }}
.logo-dark {{ display: none; }}
[data-theme="dark"] .logo-dark {{ display: inline-block; }}
[data-theme="dark"] .logo-light {{ display: none; }}
header {{ display: flex; justify-content: space-between; align-items: flex-start; padding-bottom: 6mm; border-bottom: 0.4mm solid var(--border); }}
header img {{ height: 14mm; }}
.inv-title {{ text-align: right; }}
.inv-title h1 {{ font-size: 23pt; font-weight: 800; letter-spacing: -0.02em; }}
.inv-badge {{
  display: inline-block; margin-top: 1.5mm; padding: 1.3mm 4mm; border-radius: 999px;
  background: #FF7A1C; color: #0E2148; font-size: 8.5pt; font-weight: 800; letter-spacing: 0.06em;
}}
.meta-grid {{ display: grid; grid-template-columns: 1.42fr 0.92fr 0.84fr; gap: 5mm; margin: 6mm 0; }}
.box {{ background: var(--subtle); border: 0.3mm solid var(--border); border-radius: 3mm; padding: 4mm; font-size: 8pt; line-height: 1.5; }}
.box h3 {{ font-size: 7.5pt; text-transform: uppercase; letter-spacing: 0.1em; color: var(--accent); margin-bottom: 1.5mm; }}
.box strong {{ font-weight: 800; color: var(--ink); }}
.box p {{ color: var(--sub); }}
table {{ width: 100%; border-collapse: collapse; margin-top: 2mm; font-size: 8.8pt; }}
thead th {{
  background: #0E2148; color: #FFFFFF; text-align: left; padding: 3.2mm 3.5mm;
  font-size: 7.8pt; text-transform: uppercase; letter-spacing: 0.08em;
}}
thead th.num, tbody td.num {{ text-align: right; }}
tbody td {{ padding: 3.4mm 3.5mm; border-bottom: 0.3mm solid var(--border); vertical-align: top; }}
tbody td .desc {{ font-size: 7.8pt; color: var(--sub); margin-top: 0.8mm; }}
.summary-row {{ display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 8mm; margin-top: 6mm; align-items: start; }}
.pay-box {{ background: var(--subtle); border: 0.3mm solid var(--border); border-radius: 3mm; padding: 4mm; font-size: 8.1pt; line-height: 1.55; color: var(--sub); }}
.pay-box h4 {{ color: var(--ink); font-size: 8.2pt; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 1.5mm; }}
.totals {{ font-size: 9.2pt; }}
.totals .row {{ display: flex; justify-content: space-between; padding: 2mm 0; border-bottom: 0.25mm solid var(--border); color: var(--sub); }}
.totals .row.grand {{
  border-bottom: 0; border-top: 0.6mm solid #0E2148; margin-top: 2mm; padding-top: 3mm;
  font-size: 12.5pt; font-weight: 800; color: var(--ink);
}}
.totals .row.grand span:last-child {{ color: #FF7A1C; }}
.sign-area {{ display: flex; justify-content: space-between; margin-top: 12mm; font-size: 8.2pt; color: var(--sub); }}
.sig-col {{ width: 62mm; text-align: center; border-top: 0.35mm solid var(--border); padding-top: 2mm; }}
footer {{ margin-top: 5mm; padding-top: 3.5mm; border-top: 0.3mm solid var(--border); display: flex; justify-content: space-between; font-size: 8pt; color: var(--sub); }}
</style>
</head>
<body>
  <div class="toolbar">
    <button class="sec" onclick="document.documentElement.setAttribute('data-theme', document.documentElement.getAttribute('data-theme')==='dark'?'light':'dark')">Toggle Light / Dark</button>
    <button onclick="window.print()">Print / Save PDF</button>
  </div>
  <div class="page">
    <div class="top-bar"></div>
    <div>
      <header>
        <div>
          <img class="logo-light" src="{logo_h_color}" alt="IDSL">
          <img class="logo-dark" src="{logo_h_dark}" alt="IDSL">
        </div>
        <div class="inv-title">
          <h1>INVOICE</h1>
          <div class="inv-badge">INV-2026-0042</div>
        </div>
      </header>
      <div class="meta-grid">
        <div class="box">
          <h3>From</h3>
          <strong>{b['fullName']}</strong>
          <p>{p['name']} ({p['role']})<br>{b['location']}<br>{tin_line}{c['phoneWhatsApp']}<br>{c['email']}</p>
        </div>
        <div class="box">
          <h3>Bill To</h3>
          <strong contenteditable="true">Client Company Ltd.</strong>
          <p contenteditable="true">Attention: Managing Director<br>Dhaka, Bangladesh<br>client@company.com.bd</p>
        </div>
        <div class="box">
          <h3>Details</h3>
          <p><strong>Issue Date:</strong> 06 Dec 2026<br><strong>Due Date:</strong> 20 Dec 2026<br><strong>Currency:</strong> BDT (৳)<br><strong>Status:</strong> Due on Receipt</p>
        </div>
      </div>
      <table>
        <thead>
          <tr><th style="width:8%">#</th><th>Service / Deliverable</th><th class="num" style="width:12%">Qty</th><th class="num" style="width:20%">Unit Rate</th><th class="num" style="width:20%">Amount</th></tr>
        </thead>
        <tbody>
          <tr>
            <td>01</td>
            <td><strong>Full-Stack Web Application Development</strong><div class="desc">Custom responsive web portal, admin dashboard &amp; API integration (Milestone 1)</div></td>
            <td class="num">1</td><td class="num">৳ 85,000</td><td class="num"><strong>৳ 85,000</strong></td>
          </tr>
          <tr>
            <td>02</td>
            <td><strong>Workflow Automation &amp; CRM Integration</strong><div class="desc">Automated invoice notifications, reporting pipeline &amp; webhook setup</div></td>
            <td class="num">1</td><td class="num">৳ 35,000</td><td class="num"><strong>৳ 35,000</strong></td>
          </tr>
          <tr>
            <td>03</td>
            <td><strong>Deployment, Cloud Setup &amp; Handover Training</strong><div class="desc">SSL, backups, monitoring &amp; 30-day hands-on post-launch support</div></td>
            <td class="num">1</td><td class="num">৳ 15,000</td><td class="num"><strong>৳ 15,000</strong></td>
          </tr>
        </tbody>
      </table>
      <div class="summary-row">
        <div class="pay-box">
          <h4>Payment Instructions</h4>
          {pay_body}
        </div>
        <div class="totals">
          <div class="row"><span>Subtotal</span><span>৳ 135,000</span></div>
          <div class="row"><span>Discount (0%)</span><span>৳ 0</span></div>
          <div class="row"><span>VAT / Tax (As applicable)</span><span>৳ 0</span></div>
          <div class="row grand"><span>Total Due</span><span>৳ 135,000</span></div>
        </div>
      </div>
      <div class="sign-area">
        <div class="sig-col">Client Acceptance</div>
        <div class="sig-col">{p['name']} · {p['role']}, IDSL</div>
      </div>
    </div>
    <footer>
      <div>{b['fullName']}{tin_inline} · {c['websiteDisplay']}</div>
      <div>{b['tagline']}</div>
    </footer>
  </div>
</body>
</html>"""
    p_inv_html = out / "invoice-template.html"
    p_inv_pdf = out / "invoice-template.pdf"
    p_inv_html.write_text(inv_html, encoding="utf-8")
    render_html_to_pdf(p_inv_html, p_inv_pdf)
    generated.extend([p_inv_html, p_inv_pdf])

    # ------------------------------------------------------------------
    # 5. Client Proposal / Quotation Cover (A4 — Light & Dark Editions)
    # ------------------------------------------------------------------
    for mode in ("dark", "light"):
        is_dark = mode == "dark"
        bg = "#0E2148" if is_dark else "#FFFFFF"
        panel = "#152D5E" if is_dark else "#F7F8FA"
        border = "#243F78" if is_dark else "#D8E1EC"
        ink = "#FFFFFF" if is_dark else "#0E2148"
        sub = "#CBD5E1" if is_dark else "#475569"
        cyan_t = "#38BDF8" if is_dark else "#0369A1"
        logo_u = logo_h_dark if is_dark else logo_h_color
        sym_u = sym_dark if is_dark else sym_color

        prop_html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>IDSL Proposal Cover ({mode.title()} Edition)</title>
<style>
{ff}
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; background: {bg}; color: {ink}; }}
.page {{
  width: 210mm; height: 297mm; position: relative; overflow: hidden;
  padding: 22mm 20mm 20mm 20mm; display: flex; flex-direction: column; justify-content: space-between;
}}
.ring-bg {{
  position: absolute; right: -45mm; top: 38mm; width: 150mm; height: 150mm;
  border-radius: 50%; border: 12mm solid rgba(24,164,224,{'0.10' if is_dark else '0.07'});
}}
.watermark {{ position: absolute; right: 18mm; top: 76mm; width: 62mm; opacity: {'0.14' if is_dark else '0.09'}; }}
.accent-strip {{ position: absolute; left: 0; top: 0; bottom: 0; width: 5mm; background: linear-gradient(180deg, #18A4E0 0%, #FF7A1C 100%); }}
header {{ display: flex; justify-content: space-between; align-items: center; position: relative; z-index: 2; }}
header img {{ height: 16mm; }}
.doc-tag {{
  padding: 2mm 5mm; border-radius: 999px; font-size: 8.5pt; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase;
  background: {panel}; border: 0.35mm solid {border}; color: {cyan_t};
}}
.hero {{ position: relative; z-index: 2; max-width: 145mm; margin-top: 22mm; }}
.kicker {{ font-size: 10pt; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase; color: #FF7A1C; margin-bottom: 5mm; }}
.hero h1 {{ font-size: 34pt; font-weight: 800; line-height: 1.1; letter-spacing: -0.025em; }}
.hero .bar {{ width: 28mm; height: 1.6mm; background: #FF7A1C; border-radius: 2mm; margin: 8mm 0; }}
.hero p {{ font-size: 12pt; line-height: 1.65; color: {sub}; }}
.meta-card {{
  position: relative; z-index: 2;
  background: {panel}; border: 0.35mm solid {border}; border-radius: 4mm;
  padding: 8mm 9mm; display: grid; grid-template-columns: 1fr 1fr; gap: 6mm 10mm;
}}
.meta-item label {{ display: block; font-size: 7.5pt; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase; color: {cyan_t}; margin-bottom: 1.5mm; }}
.meta-item div {{ font-size: 10.5pt; font-weight: 700; color: {ink}; }}
.meta-item small {{ display: block; font-size: 8.5pt; color: {sub}; font-weight: 500; margin-top: 0.8mm; }}
footer {{
  position: relative; z-index: 2; border-top: 0.35mm solid {border}; padding-top: 5mm;
  display: flex; justify-content: space-between; font-size: 8.5pt; color: {sub};
}}
footer b {{ color: {cyan_t}; }}
</style>
</head>
<body>
  <div class="page">
    <div class="accent-strip"></div>
    <div class="ring-bg"></div>
    <img class="watermark" src="{sym_u}" alt="">
    <header>
      <img src="{logo_u}" alt="IDSL">
      <div class="doc-tag">Technical Proposal &amp; Quotation</div>
    </header>
    <div class="hero">
      <div class="kicker">Software · Automation · Support</div>
      <h1>Custom Software &amp; Digital Transformation Proposal</h1>
      <div class="bar"></div>
      <p>Architecture, delivery roadmap, timeline, and transparent commercial scope prepared collaboratively for your team.</p>
    </div>
    <div class="meta-card">
      <div class="meta-item"><label>Prepared For</label><div>Client Organization Name</div><small>Dhaka, Bangladesh</small></div>
      <div class="meta-item"><label>Prepared By</label><div>{b['fullName']}</div><small>{p['name']} · {p['role']}</small></div>
      <div class="meta-item"><label>Document Reference</label><div>PROP-IDSL-2026-01</div><small>Valid for 30 calendar days</small></div>
      <div class="meta-item"><label>Contact</label><div>{c['email']}</div><small>{c['phoneWhatsApp']}</small></div>
    </div>
    <footer>
      <div>{b['location']}</div>
      <div><b>{b['tagline']}</b></div>
    </footer>
  </div>
</body>
</html>"""
        p_ph = out / f"proposal-cover-{mode}.html"
        p_pp = out / f"proposal-cover-{mode}.pdf"
        p_ph.write_text(prop_html, encoding="utf-8")
        render_html_to_pdf(p_ph, p_pp)
        generated.extend([p_ph, p_pp])

    # ------------------------------------------------------------------
    # 6. Employee ID Card Badge (CR80 54x86 mm, Front & Back — Light & Dark)
    # ------------------------------------------------------------------
    for mode in ("dark", "light"):
        is_dark = mode == "dark"
        bg = "#0E2148" if is_dark else "#FFFFFF"
        bg2 = "#081226" if is_dark else "#F7F8FA"
        ink = "#FFFFFF" if is_dark else "#0E2148"
        sub = "#CBD5E1" if is_dark else "#475569"
        border = "#243F78" if is_dark else "#D8E1EC"
        accent = "#38BDF8" if is_dark else "#0369A1"
        logo_u = logo_h_dark if is_dark else logo_h_color
        sym_u = sym_dark if is_dark else sym_color

        id_html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>IDSL Employee ID Badge ({mode.title()})</title>
<style>
{ff}
@page {{ size: 54mm 86mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; }}
.badge {{
  width: 54mm; height: 86mm; position: relative; overflow: hidden;
  page-break-after: always; break-after: page;
  background: {bg}; color: {ink};
  display: flex; flex-direction: column; justify-content: space-between;
  padding: 5mm 4.5mm 4.5mm;
}}
.badge:last-child {{ page-break-after: auto; break-after: auto; }}
.slot {{ width: 12mm; height: 2.6mm; border-radius: 2mm; background: {'#050B18' if is_dark else '#E2E8F0'}; margin: 0 auto 3.5mm; }}
.top-stripe {{ position: absolute; top: 0; left: 0; right: 0; height: 2.2mm; background: linear-gradient(90deg, #18A4E0, #FF7A1C); }}
.logo {{ display: block; height: 8mm; margin: 0 auto; }}
.photo {{
  width: 24mm; height: 24mm; border-radius: 50%; margin: 4mm auto 3mm;
  background: {bg2}; border: 0.8mm solid #18A4E0;
  display: flex; align-items: center; justify-content: center;
  font-size: 7pt; font-weight: 700; color: {sub}; text-align: center;
}}
.name {{ text-align: center; font-size: 11pt; font-weight: 800; letter-spacing: -0.02em; }}
.role {{ text-align: center; font-size: 7pt; font-weight: 700; color: #FF7A1C; margin-top: 0.8mm; }}
.dept {{ text-align: center; font-size: 6.5pt; color: {sub}; margin-top: 0.8mm; }}
.id-pill {{
  margin: 3.5mm auto 0; padding: 1.2mm 4mm; border-radius: 999px;
  background: {bg2}; border: 0.3mm solid {border};
  font-size: 7.5pt; font-weight: 800; letter-spacing: 0.1em; color: {accent}; text-align: center;
}}
.foot {{ text-align: center; font-size: 6pt; color: {sub}; border-top: 0.25mm solid {border}; padding-top: 2mm; }}
.back-box {{ background: {bg2}; border: 0.3mm solid {border}; border-radius: 2.5mm; padding: 2.5mm 2.6mm; font-size: 5.3pt; line-height: 1.45; color: {sub}; overflow-wrap: anywhere; }}
.back-box b {{ color: {ink}; }}
.sym-back {{ width: 11mm; margin: 1mm auto; display: block; }}
</style>
</head>
<body>
  <div class="badge">
    <div class="top-stripe"></div>
    <div>
      <div class="slot"></div>
      <img class="logo" src="{logo_u}" alt="IDSL">
      <div class="photo">EMPLOYEE<br>PHOTO</div>
      <div class="name">{p['name']}</div>
      <div class="role">{p['role']}</div>
      <div class="dept">{p['department']}</div>
      <div class="id-pill">ID: {p['employeeId']}</div>
    </div>
    <div class="foot">{c['websiteDisplay']} · {b['cityCountry']}</div>
  </div>
  <div class="badge">
    <div class="top-stripe"></div>
    <div>
      <div class="slot"></div>
      <img class="sym-back" src="{sym_u}" alt="IDSL">
      <div class="back-box" style="margin-top:3mm">
        <b>Email:</b> {p['email']}<br>
        <b>Phone / WA Business:</b> {p['phone']}<br>
        <b>Blood Group:</b> {p['bloodGroup']}<br>
        <b>Valid:</b> Active Employee
      </div>
      <div class="back-box" style="margin-top:3mm">
        <b>If found, please return to:</b><br>
        {b['fullName']}<br>
        {b['location']}<br>
        {c['email']}
      </div>
    </div>
    <div class="foot" style="color:{accent};font-weight:700">{b['tagline']}</div>
  </div>
</body>
</html>"""
        p_idh = out / f"id-card-badge-{mode}.html"
        p_idp = out / f"id-card-badge-{mode}.pdf"
        p_idh.write_text(id_html, encoding="utf-8")
        render_html_to_pdf(p_idh, p_idp)
        generated.extend([p_idh, p_idp])

    # ------------------------------------------------------------------
    # 7. DL Envelopes (220x110 mm — Light & Dark Editions)
    # ------------------------------------------------------------------
    for mode in ("light", "dark"):
        is_dark = mode == "dark"
        bg = "#0E2148" if is_dark else "#FFFFFF"
        ink = "#FFFFFF" if is_dark else "#0E2148"
        sub = "#CBD5E1" if is_dark else "#475569"
        logo_u = logo_h_dark if is_dark else logo_h_color
        env_html = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>IDSL DL Envelope ({mode.title()})</title><style>
{ff}
@page {{ size: 220mm 110mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; background: {bg}; color: {ink}; }}
.env {{ width: 220mm; height: 110mm; position: relative; overflow: hidden; padding: 11mm 14mm; display: flex; flex-direction: column; justify-content: space-between; }}
.bar {{ position: absolute; left: 0; bottom: 0; right: 0; height: 3.5mm; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 70%, #FF7A1C 100%); }}
.top {{ display: flex; justify-content: space-between; align-items: flex-start; }}
.top img {{ height: 13mm; }}
.from {{ font-size: 7.5pt; color: {sub}; line-height: 1.5; margin-top: 2mm; }}
.stamp-box {{ width: 24mm; height: 28mm; border: 0.35mm dashed {'rgba(255,255,255,0.25)' if is_dark else '#CBD5E1'}; border-radius: 2mm; display: flex; align-items: center; justify-content: center; font-size: 6.5pt; color: {sub}; letter-spacing: 0.08em; }}
.to {{ margin-left: 92mm; margin-bottom: 10mm; font-size: 9pt; color: {sub}; line-height: 2; }}
.to-line {{ width: 92mm; border-bottom: 0.3mm solid {'rgba(255,255,255,0.22)' if is_dark else '#CBD5E1'}; height: 6mm; }}
</style></head><body>
  <div class="env">
    <div class="bar"></div>
    <div class="top">
      <div>
        <img src="{logo_u}" alt="IDSL">
        <div class="from">{b['location']}<br>{c['email']} · {c['websiteDisplay']}</div>
      </div>
      <div class="stamp-box">STAMP</div>
    </div>
    <div class="to">
      <div style="font-size:7pt;font-weight:800;letter-spacing:0.12em;text-transform:uppercase;color:{'#38BDF8' if is_dark else '#0369A1'}">To</div>
      <div class="to-line"></div>
      <div class="to-line"></div>
      <div class="to-line"></div>
    </div>
  </div>
</body></html>"""
        p_eh = out / f"envelope-dl-{mode}.html"
        p_ep = out / f"envelope-dl-{mode}.pdf"
        p_eh.write_text(env_html, encoding="utf-8")
        render_html_to_pdf(p_eh, p_ep)
        generated.extend([p_eh, p_ep])

    # ------------------------------------------------------------------
    # 8. Official Company Rubber Stamp / Corporate Seal (Navy, Black, White)
    # ------------------------------------------------------------------
    vb, sym_navy_inner = svg_inner_and_viewbox("idsl-symbol-mono-navy.svg")
    _, sym_black_inner = svg_inner_and_viewbox("idsl-symbol-black.svg")
    _, sym_white_inner = svg_inner_and_viewbox("idsl-symbol-white.svg")

    stamp_variants = [
        ("navy", "#0E2148", sym_navy_inner),
        ("black", "#000000", sym_black_inner),
        ("white", "#FFFFFF", sym_white_inner),
    ]
    for sname, stroke_c, sym_in in stamp_variants:
        stamp_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
  <defs>
    <path id="topArc" d="M 76,274 A 182,182 0 1,1 436,274" fill="none"/>
    <path id="botArc" d="M 60,268 A 196,196 0 0,0 452,268" fill="none"/>
  </defs>
  <circle cx="256" cy="256" r="238" fill="none" stroke="{stroke_c}" stroke-width="10"/>
  <circle cx="256" cy="256" r="222" fill="none" stroke="{stroke_c}" stroke-width="3.5"/>
  <circle cx="256" cy="256" r="144" fill="none" stroke="{stroke_c}" stroke-width="3.5"/>
  <text fill="{stroke_c}" font-family="DejaVu Sans, Manrope, sans-serif" font-size="25" font-weight="800" letter-spacing="2.4">
    <textPath href="#topArc" startOffset="50%" text-anchor="middle">ISAAC DIGITAL SOLUTION LAB</textPath>
  </text>
  <text fill="{stroke_c}" font-family="DejaVu Sans, Manrope, sans-serif" font-size="23" font-weight="700" letter-spacing="3.6">
    <textPath href="#botArc" startOffset="50%" text-anchor="middle">DHAKA · BANGLADESH</textPath>
  </text>
  <rect x="-7" y="-7" width="14" height="14" rx="2.5" fill="{stroke_c}" transform="translate(76 286) rotate(-32)"/>
  <rect x="-7" y="-7" width="14" height="14" rx="2.5" fill="{stroke_c}" transform="translate(436 286) rotate(-32)"/>
  <g transform="translate(174 150) scale(0.64)">
    {sym_in}
  </g>
  <text x="256" y="346" text-anchor="middle" fill="{stroke_c}" font-family="DejaVu Sans, Manrope, sans-serif" font-size="28" font-weight="800" letter-spacing="6">IDSL</text>
</svg>
"""
        p_ssvg = out / f"official-stamp-{sname}.svg"
        p_spng = out / f"official-stamp-{sname}-1024.png"
        p_ssvg.write_text(stamp_svg, encoding="utf-8")
        cairosvg.svg2png(bytestring=stamp_svg.encode("utf-8"), write_to=str(p_spng), output_width=1024, output_height=1024)
        generated.extend([p_ssvg, p_spng])

    return generated


if __name__ == "__main__":
    files = build_stationery()
    print(f"Generated {len(files)} stationery files.")
