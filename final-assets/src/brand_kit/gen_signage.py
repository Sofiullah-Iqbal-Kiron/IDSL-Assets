"""Generate IDSL Physical Signage & Event Banners in Light & Dark modes (HTML, print PDF, high-res PNG)."""
from __future__ import annotations

from pathlib import Path

from common import (
    BRAND_KIT,
    font_face_css,
    load_config,
    render_html_to_pdf,
    render_html_to_png,
    svg_data_uri,
)


def build_signage() -> list[Path]:
    cfg = load_config()
    out = BRAND_KIT / "signage"
    out.mkdir(parents=True, exist_ok=True)
    generated: list[Path] = []

    b = cfg["brand"]
    c = cfg["contact"]
    svcs = cfg["services"]
    ff = font_face_css(relative_to=out)

    logo_ht_dark = svg_data_uri("idsl-horizontal-tagline-on-dark.svg")
    logo_ht_light = svg_data_uri("idsl-horizontal-tagline-color.svg")
    logo_st_dark = svg_data_uri("idsl-stacked-tagline-on-dark.svg")
    logo_st_light = svg_data_uri("idsl-stacked-tagline-color.svg")
    sym_dark = svg_data_uri("idsl-symbol-on-dark.svg")
    sym_light = svg_data_uri("idsl-symbol-color.svg")

    for mode in ("dark", "light"):
        is_dark = mode == "dark"
        bg = "#0E2148" if is_dark else "#FFFFFF"
        bg_deep = "#081226" if is_dark else "#F7F8FA"
        ink = "#FFFFFF" if is_dark else "#0E2148"
        sub = "#CBD5E1" if is_dark else "#475569"
        cyan_t = "#38BDF8" if is_dark else "#0369A1"
        border = "#243F78" if is_dark else "#D8E1EC"
        logo_ht = logo_ht_dark if is_dark else logo_ht_light
        logo_st = logo_st_dark if is_dark else logo_st_light
        sym = sym_dark if is_dark else sym_light

        # 1. Office Fascia Signboard (3000x900 mm -> 10:3 ratio, 300x90 mm print sheet / 2000x600 px)
        sign_html = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>IDSL Office Signboard ({mode.title()})</title><style>
{ff}
@page {{ size: 300mm 90mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; background: {bg}; color: {ink}; width: 2000px; height: 600px; overflow: hidden; }}
@media print {{ body {{ width: 300mm; height: 90mm; }} }}
.board {{
  width: 100%; height: 100%; position: relative; overflow: hidden;
  background: {'radial-gradient(circle at 22% 50%, #17346E 0%, #0E2148 58%, #081226 100%)' if is_dark else 'linear-gradient(135deg, #FFFFFF 0%, #F4F7FB 100%)'};
  padding: 0 7%; display: flex; align-items: center; justify-content: space-between;
}}
.ring {{
  position: absolute; right: -8%; top: -45%; width: 42%; aspect-ratio: 1;
  border-radius: 50%; border: 28px solid rgba(24,164,224,{'0.10' if is_dark else '0.08'});
}}
.stripe {{ position: absolute; left: 0; bottom: 0; right: 0; height: 14px; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 68%, #FF7A1C 100%); }}
.logo {{ height: 56%; position: relative; z-index: 2; }}
.right {{ position: relative; z-index: 2; text-align: right; border-left: 3px solid {border}; padding-left: 48px; }}
.services {{ font-size: 28px; font-weight: 800; letter-spacing: 0.04em; color: {ink}; }}
.services span {{ color: #FF7A1C; margin: 0 10px; }}
.contact {{ font-size: 22px; font-weight: 600; color: {cyan_t}; margin-top: 14px; }}
.addr {{ font-size: 18px; color: {sub}; margin-top: 8px; }}
@media print {{
  .stripe {{ height: 2.4mm; }}
  .right {{ padding-left: 7mm; border-left-width: 0.5mm; }}
  .services {{ font-size: 11.5pt; }}
  .contact {{ font-size: 9pt; margin-top: 2mm; }}
  .addr {{ font-size: 7.5pt; margin-top: 1mm; }}
}}
</style></head><body>
  <div class="board">
    <div class="ring"></div>
    <div class="stripe"></div>
    <img class="logo" src="{logo_ht}" alt="IDSL">
    <div class="right">
      <div class="services">Web &amp; Software <span>·</span> Automation <span>·</span> IT Support</div>
      <div class="contact">{c['websiteDisplay']} · {c['phoneWhatsApp']}</div>
      <div class="addr">{b['location']}</div>
    </div>
  </div>
</body></html>"""
        p_sh = out / f"office-signboard-{mode}.html"
        p_spdf = out / f"office-signboard-{mode}.pdf"
        p_spng = out / f"office-signboard-{mode}.png"
        p_sh.write_text(sign_html, encoding="utf-8")
        render_html_to_pdf(p_sh, p_spdf)
        render_html_to_png(sign_html, p_spng, 2000, 600)
        generated.extend([p_sh, p_spdf, p_spng])

        # 2. Reception / Glass Door Plaque (1200x600 mm -> 2:1, 1600x800 px / 240x120 mm)
        plaque_html = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>IDSL Reception Plaque ({mode.title()})</title><style>
{ff}
@page {{ size: 240mm 120mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; width: 1600px; height: 800px; overflow: hidden; background: {bg}; color: {ink}; }}
@media print {{ body {{ width: 240mm; height: 120mm; }} }}
.plaque {{
  width: 100%; height: 100%; position: relative;
  background: {'radial-gradient(circle at 50% 42%, #16326A 0%, #0E2148 65%, #081226 100%)' if is_dark else '#FFFFFF'};
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 28px;
  border: 24px solid {bg_deep};
}}
.bolt {{ position: absolute; width: 26px; height: 26px; border-radius: 50%; background: {'#334E88' if is_dark else '#CBD5E1'}; border: 4px solid {'#1E3A73' if is_dark else '#94A3B8'}; }}
.b1 {{ top: 34px; left: 34px; }} .b2 {{ top: 34px; right: 34px; }} .b3 {{ bottom: 34px; left: 34px; }} .b4 {{ bottom: 34px; right: 34px; }}
.logo {{ height: 42%; }}
.meta {{ font-size: 22px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: {cyan_t}; }}
.sub {{ font-size: 18px; color: {sub}; }}
@media print {{
  .plaque {{ border-width: 4mm; gap: 4mm; }}
  .bolt {{ width: 4mm; height: 4mm; border-width: 0.6mm; }}
  .b1 {{ top: 5mm; left: 5mm; }} .b2 {{ top: 5mm; right: 5mm; }} .b3 {{ bottom: 5mm; left: 5mm; }} .b4 {{ bottom: 5mm; right: 5mm; }}
  .meta {{ font-size: 8.5pt; }}
  .sub {{ font-size: 7pt; }}
}}
</style></head><body>
  <div class="plaque">
    <div class="bolt b1"></div><div class="bolt b2"></div><div class="bolt b3"></div><div class="bolt b4"></div>
    <img class="logo" src="{logo_ht}" alt="IDSL">
    <div class="meta">Software Engineering · Automation · IT Support</div>
    <div class="sub">{b['location']} · {c['websiteDisplay']}</div>
  </div>
</body></html>"""
        p_ph = out / f"reception-plaque-{mode}.html"
        p_ppdf = out / f"reception-plaque-{mode}.pdf"
        p_ppng = out / f"reception-plaque-{mode}.png"
        p_ph.write_text(plaque_html, encoding="utf-8")
        render_html_to_pdf(p_ph, p_ppdf)
        render_html_to_png(plaque_html, p_ppng, 1600, 800)
        generated.extend([p_ph, p_ppdf, p_ppng])

        # 3. Roll-Up Standee Banner (800x2000 mm -> 2:5 ratio, 800x2000 px / 80x200 mm scaled 1:10 print PDF)
        cards_html = "".join(
            f"""<div class="svc">
              <div class="num">{s['num']}</div>
              <div><div class="st">{s['title']}</div><div class="sd">{s['short']}</div></div>
            </div>"""
            for s in svcs
        )
        rollup_html = f"""<!doctype html>
<html><head><meta charset="utf-8"><title>IDSL Roll-Up Banner ({mode.title()})</title><style>
{ff}
@page {{ size: 80mm 200mm; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; width: 800px; height: 2000px; overflow: hidden; background: {bg}; color: {ink}; }}
@media print {{ body {{ width: 80mm; height: 200mm; }} }}
.banner {{
  width: 100%; height: 100%; position: relative; overflow: hidden;
  background: {'linear-gradient(180deg, #0E2148 0%, #081226 100%)' if is_dark else 'linear-gradient(180deg, #FFFFFF 0%, #F1F5FA 100%)'};
  padding: 90px 64px 74px; display: flex; flex-direction: column; justify-content: space-between;
}}
.top-stripe {{ position: absolute; top: 0; left: 0; right: 0; height: 16px; background: linear-gradient(90deg, #18A4E0, #FF7A1C); }}
.watermark {{ position: absolute; right: -120px; top: 520px; width: 420px; opacity: {'0.06' if is_dark else '0.05'}; }}
.head {{ text-align: center; position: relative; z-index: 2; }}
.head img {{ width: 420px; }}
.headline {{ margin-top: 52px; font-size: 56px; font-weight: 800; line-height: 1.1; letter-spacing: -0.025em; }}
.headline span {{ color: #FF7A1C; }}
.sublead {{ margin-top: 20px; font-size: 24px; line-height: 1.5; color: {sub}; }}
.svcs {{ display: flex; flex-direction: column; gap: 24px; position: relative; z-index: 2; }}
.svc {{
  display: flex; gap: 22px; align-items: flex-start;
  background: {'rgba(21,45,94,0.78)' if is_dark else '#FFFFFF'};
  border: 2px solid {border}; border-radius: 20px; padding: 28px;
}}
.svc .num {{
  width: 54px; height: 54px; border-radius: 14px; flex-shrink: 0;
  background: rgba(24,164,224,0.16); color: {cyan_t};
  display: flex; align-items: center; justify-content: center; font-size: 22px; font-weight: 800;
}}
.svc .st {{ font-size: 26px; font-weight: 800; }}
.svc .sd {{ font-size: 19px; color: {sub}; margin-top: 6px; line-height: 1.45; }}
.foot {{
  position: relative; z-index: 2; text-align: center;
  background: {'#152D5E' if is_dark else '#0E2148'}; color: #FFFFFF;
  border-radius: 22px; padding: 34px 28px;
}}
.foot .cta {{ font-size: 28px; font-weight: 800; color: #38BDF8; }}
.foot .info {{ font-size: 21px; margin-top: 10px; color: #E2E8F0; }}
.foot .addr {{ font-size: 17px; margin-top: 8px; color: #94A3B8; }}
@media print {{
  .banner {{ padding: 9mm 6.4mm 7.4mm; }}
  .top-stripe {{ height: 1.8mm; }}
  .watermark {{ right: -12mm; top: 52mm; width: 42mm; }}
  .head img {{ width: 42mm; }}
  .headline {{ margin-top: 5.2mm; font-size: 15.5pt; }}
  .sublead {{ margin-top: 2mm; font-size: 6.8pt; }}
  .svcs {{ gap: 2.4mm; }}
  .svc {{ gap: 2.2mm; border-width: 0.25mm; border-radius: 2mm; padding: 2.8mm; }}
  .svc .num {{ width: 5.4mm; height: 5.4mm; border-radius: 1.4mm; font-size: 6.2pt; }}
  .svc .st {{ font-size: 7.4pt; }}
  .svc .sd {{ font-size: 5.4pt; margin-top: 0.6mm; }}
  .foot {{ border-radius: 2.2mm; padding: 3.4mm 2.8mm; }}
  .foot .cta {{ font-size: 8pt; }}
  .foot .info {{ font-size: 6pt; margin-top: 1mm; }}
  .foot .addr {{ font-size: 4.8pt; margin-top: 0.8mm; }}
}}
</style></head><body>
  <div class="banner">
    <div class="top-stripe"></div>
    <img class="watermark" src="{sym}" alt="">
    <div class="head">
      <img src="{logo_st}" alt="IDSL">
      <div class="headline">Software built to <span>solve real problems.</span></div>
      <div class="sublead">Your dependable engineering &amp; automation partner in Dhaka.</div>
    </div>
    <div class="svcs">{cards_html}</div>
    <div class="foot">
      <div class="cta">{c['phone']} · WhatsApp Business</div>
      <div class="info">{c['email']}</div>
      <div class="addr">{b['location']}</div>
    </div>
  </div>
</body></html>"""
        p_rh = out / f"rollup-banner-{mode}.html"
        p_rpdf = out / f"rollup-banner-{mode}.pdf"
        p_rpng = out / f"rollup-banner-{mode}.png"
        p_rh.write_text(rollup_html, encoding="utf-8")
        render_html_to_pdf(p_rh, p_rpdf)
        render_html_to_png(rollup_html, p_rpng, 800, 2000)
        generated.extend([p_rh, p_rpdf, p_rpng])

    return generated


if __name__ == "__main__":
    files = build_signage()
    print(f"Generated {len(files)} signage files.")
