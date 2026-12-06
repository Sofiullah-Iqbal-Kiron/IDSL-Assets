"""Generate complete IDSL Social Media & Marketing Kit in both Dark & Light modes."""
from __future__ import annotations

from pathlib import Path

from common import (
    BRAND_KIT,
    font_face_css,
    load_config,
    render_html_to_png,
    svg_data_uri,
)


def _theme(mode: str) -> dict:
    is_dark = mode == "dark"
    return {
        "is_dark": is_dark,
        "bg": "#0E2148" if is_dark else "#FFFFFF",
        "bg_grad": (
            "radial-gradient(circle at 78% 28%, #1A3A78 0%, #0E2148 56%, #081226 100%)"
            if is_dark
            else "radial-gradient(circle at 82% 24%, #E8F4FC 0%, #F7F9FC 55%, #FFFFFF 100%)"
        ),
        "panel": "rgba(21,45,94,0.78)" if is_dark else "#FFFFFF",
        "panel_solid": "#152D5E" if is_dark else "#F7F8FA",
        "border": "#243F78" if is_dark else "#D8E1EC",
        "ink": "#FFFFFF" if is_dark else "#0E2148",
        "sub": "#CBD5E1" if is_dark else "#475569",
        "cyan_t": "#38BDF8" if is_dark else "#0369A1",
        "orange_t": "#FF8F3F" if is_dark else "#C2410C",
        "ring_op": "0.10" if is_dark else "0.08",
        "logo_h": svg_data_uri("idsl-horizontal-on-dark.svg" if is_dark else "idsl-horizontal-color.svg"),
        "logo_ht": svg_data_uri("idsl-horizontal-tagline-on-dark.svg" if is_dark else "idsl-horizontal-tagline-color.svg"),
        "logo_st": svg_data_uri("idsl-stacked-tagline-on-dark.svg" if is_dark else "idsl-stacked-tagline-color.svg"),
        "sym": svg_data_uri("idsl-symbol-on-dark.svg" if is_dark else "idsl-symbol-color.svg"),
    }


def build_social_kit() -> list[Path]:
    cfg = load_config()
    out = BRAND_KIT / "social"
    out.mkdir(parents=True, exist_ok=True)
    generated: list[Path] = []

    b = cfg["brand"]
    c = cfg["contact"]
    ff = font_face_css()

    # 1. Light covers to pair with existing dark covers (LinkedIn & Facebook)
    t_l = _theme("light")
    li_light = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1584px; height: 396px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t_l['bg_grad']}; color: {t_l['ink']}; position: relative; display: flex; align-items: center; justify-content: flex-end; padding: 0 76px; }}
.stripe {{ position: absolute; bottom: 0; left: 0; right: 0; height: 8px; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 68%, #FF7A1C 100%); }}
.ring {{ position: absolute; right: -80px; top: -180px; width: 480px; height: 480px; border-radius: 50%; border: 36px solid rgba(24,164,224,0.08); }}
.wrap {{ display: flex; align-items: center; gap: 56px; position: relative; z-index: 2; }}
.wrap img {{ height: 154px; }}
.copy {{ border-left: 2px solid {t_l['border']}; padding-left: 40px; }}
.kicker {{ font-size: 16px; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: {t_l['orange_t']}; }}
.title {{ font-size: 32px; font-weight: 800; margin-top: 8px; letter-spacing: -0.02em; }}
.sub {{ font-size: 18px; color: {t_l['sub']}; margin-top: 8px; }}
</style></head><body>
  <div class="ring"></div><div class="stripe"></div>
  <div class="wrap">
    <img src="{t_l['logo_ht']}" alt="IDSL">
    <div class="copy">
      <div class="kicker">Dhaka · Bangladesh</div>
      <div class="title">Custom Software · Automation · IT Support</div>
      <div class="sub">{c['websiteDisplay']} · {c['email']}</div>
    </div>
  </div>
</body></html>"""
    p = out / "cover-linkedin-light-1584x396.png"
    render_html_to_png(li_light, p, 1584, 396)
    generated.append(p)

    fb_light = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1640px; height: 924px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t_l['bg_grad']}; color: {t_l['ink']}; position: relative; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 28px; }}
.stripe {{ position: absolute; bottom: 0; left: 0; right: 0; height: 12px; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 68%, #FF7A1C 100%); }}
.ring {{ position: absolute; left: -160px; top: -160px; width: 620px; height: 620px; border-radius: 50%; border: 48px solid rgba(24,164,224,0.07); }}
.logo {{ height: 240px; position: relative; z-index: 2; }}
.pill {{ position: relative; z-index: 2; padding: 14px 32px; border-radius: 999px; background: #FFFFFF; border: 2px solid {t_l['border']}; font-size: 24px; font-weight: 700; color: {t_l['cyan_t']}; }}
.meta {{ position: relative; z-index: 2; font-size: 22px; color: {t_l['sub']}; font-weight: 600; }}
</style></head><body>
  <div class="ring"></div><div class="stripe"></div>
  <img class="logo" src="{t_l['logo_ht']}" alt="IDSL">
  <div class="pill">Web &amp; Full-Stack · Business Automation · Hands-On IT Support</div>
  <div class="meta">{c['websiteDisplay']} · {b['cityCountry']}</div>
</body></html>"""
    p = out / "cover-facebook-light-1640x924.png"
    render_html_to_png(fb_light, p, 1640, 924)
    generated.append(p)

    # 2. All Dual-Mode Social & Marketing Templates (Dark + Light)
    for mode in ("dark", "light"):
        t = _theme(mode)

        # 2a. YouTube Channel Banner (2560x1440, core centered in 1546x423 safe zone)
        yt_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 2560px; height: 1440px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; display: flex; align-items: center; justify-content: center; }}
.ring-a {{ position: absolute; width: 1180px; height: 1180px; border-radius: 50%; border: 4px dashed rgba(24,164,224,{'0.16' if t['is_dark'] else '0.14'}); }}
.ring-b {{ position: absolute; width: 1620px; height: 1620px; border-radius: 50%; border: 2px solid rgba(255,122,28,{'0.12' if t['is_dark'] else '0.10'}); }}
.safe {{
  width: 1480px; height: 380px; position: relative; z-index: 2;
  display: flex; align-items: center; justify-content: space-between; padding: 0 56px;
}}
.safe img {{ height: 224px; }}
.info {{ border-left: 3px solid {t['border']}; padding-left: 52px; max-width: 640px; }}
.kicker {{ font-size: 22px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase; color: #FF7A1C; }}
.title {{ font-size: 46px; font-weight: 800; line-height: 1.15; margin-top: 12px; letter-spacing: -0.02em; }}
.meta {{ font-size: 26px; font-weight: 600; color: {t['cyan_t']}; margin-top: 14px; }}
</style></head><body>
  <div class="ring-a"></div><div class="ring-b"></div>
  <div class="safe">
    <img src="{t['logo_ht']}" alt="IDSL">
    <div class="info">
      <div class="kicker">Software · Automation · Support</div>
      <div class="title">Engineering builds, tutorials &amp; real-world fixes.</div>
      <div class="meta">{c['websiteDisplay']} · {c['socials']['youtube']}</div>
    </div>
  </div>
</body></html>"""
        p = out / f"youtube-banner-{mode}-2560x1440.png"
        render_html_to_png(yt_html, p, 2560, 1440)
        generated.append(p)

        # 2b. X / Twitter Header (1500x500)
        x_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1500px; height: 500px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; display: flex; align-items: center; justify-content: flex-end; padding: 0 88px; }}
.stripe {{ position: absolute; bottom: 0; left: 0; right: 0; height: 10px; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 68%, #FF7A1C 100%); }}
.ring {{ position: absolute; right: -100px; top: -150px; width: 520px; height: 520px; border-radius: 50%; border: 40px solid rgba(24,164,224,{t['ring_op']}); }}
.wrap {{ display: flex; align-items: center; gap: 52px; position: relative; z-index: 2; }}
.wrap img {{ height: 180px; }}
.copy {{ border-left: 2px solid {t['border']}; padding-left: 44px; max-width: 520px; }}
.tag {{ font-size: 16px; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: #FF7A1C; }}
.h1 {{ font-size: 36px; font-weight: 800; line-height: 1.15; margin-top: 10px; }}
.sub {{ font-size: 20px; color: {t['cyan_t']}; font-weight: 700; margin-top: 12px; }}
</style></head><body>
  <div class="ring"></div><div class="stripe"></div>
  <div class="wrap">
    <img src="{t['logo_ht']}" alt="IDSL">
    <div class="copy">
      <div class="tag">Dhaka Software Studio</div>
      <div class="h1">Web, custom software &amp; smart automation.</div>
      <div class="sub">{c['websiteDisplay']} · {c['socials']['x']}</div>
    </div>
  </div>
</body></html>"""
        p = out / f"x-twitter-header-{mode}-1500x500.png"
        render_html_to_png(x_html, p, 1500, 500)
        generated.append(p)

        # 2c. GitHub Organization Social Preview (1280x640)
        gh_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1280px; height: 640px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; padding: 68px 80px; display: flex; flex-direction: column; justify-content: space-between; }}
.grid-bg {{ position: absolute; inset: 0; background-image: radial-gradient(rgba(24,164,224,{'0.14' if t['is_dark'] else '0.12'}) 1.5px, transparent 1.5px); background-size: 36px 36px; }}
.stripe {{ position: absolute; left: 0; top: 0; bottom: 0; width: 14px; background: linear-gradient(180deg, #18A4E0, #FF7A1C); }}
.top {{ position: relative; z-index: 2; display: flex; justify-content: space-between; align-items: center; }}
.top img {{ height: 92px; }}
.gh-pill {{ padding: 10px 22px; border-radius: 999px; background: {t['panel']}; border: 2px solid {t['border']}; font-family: monospace; font-size: 20px; font-weight: 700; color: {t['cyan_t']}; }}
.mid {{ position: relative; z-index: 2; max-width: 920px; }}
.mid h1 {{ font-size: 56px; font-weight: 800; line-height: 1.1; letter-spacing: -0.025em; }}
.mid h1 span {{ color: #FF7A1C; }}
.mid p {{ font-size: 24px; color: {t['sub']}; margin-top: 18px; line-height: 1.45; }}
.chips {{ position: relative; z-index: 2; display: flex; gap: 16px; }}
.chip {{ padding: 10px 20px; border-radius: 12px; background: {t['panel']}; border: 1.5px solid {t['border']}; font-size: 18px; font-weight: 700; color: {t['ink']}; }}
</style></head><body>
  <div class="grid-bg"></div><div class="stripe"></div>
  <div class="top"><img src="{t['logo_h']}" alt="IDSL"><div class="gh-pill">{c['socials']['github']}</div></div>
  <div class="mid">
    <h1>Open tooling &amp; <span>dependable software.</span></h1>
    <p>Engineering templates, web apps, and business automation built by Isaac Digital Solution Lab in Dhaka.</p>
  </div>
  <div class="chips">
    <div class="chip">Full-Stack Web</div><div class="chip">Automation &amp; APIs</div><div class="chip">Cloud &amp; DevOps</div><div class="chip">{b['tagline']}</div>
  </div>
</body></html>"""
        p = out / f"github-org-banner-{mode}-1280x640.png"
        render_html_to_png(gh_html, p, 1280, 640)
        generated.append(p)

        # 2d. Open Graph (OG) Website Link Preview (1200x630)
        og_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1200px; height: 630px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; padding: 66px 76px; display: flex; flex-direction: column; justify-content: space-between; }}
.ring {{ position: absolute; right: -120px; bottom: -140px; width: 520px; height: 520px; border-radius: 50%; border: 44px solid rgba(24,164,224,{t['ring_op']}); }}
.sym-bg {{ position: absolute; right: 70px; bottom: 56px; width: 210px; opacity: {'0.16' if t['is_dark'] else '0.12'}; }}
.stripe {{ position: absolute; bottom: 0; left: 0; right: 0; height: 10px; background: linear-gradient(90deg, #0E2148, #18A4E0, #FF7A1C); }}
.logo {{ height: 86px; position: relative; z-index: 2; align-self: flex-start; }}
.hero {{ position: relative; z-index: 2; max-width: 780px; }}
.hero h1 {{ font-size: 56px; font-weight: 800; line-height: 1.08; letter-spacing: -0.025em; }}
.hero h1 span {{ color: #FF7A1C; }}
.hero p {{ font-size: 24px; color: {t['sub']}; margin-top: 16px; line-height: 1.45; }}
.foot {{ position: relative; z-index: 2; display: flex; justify-content: space-between; align-items: center; font-size: 20px; font-weight: 700; color: {t['cyan_t']}; }}
</style></head><body>
  <div class="ring"></div><img class="sym-bg" src="{t['sym']}" alt=""><div class="stripe"></div>
  <img class="logo" src="{t['logo_h']}" alt="IDSL">
  <div class="hero">
    <h1>Let’s fix your <span>tech issues</span> together.</h1>
    <p>Websites, custom software, automation &amp; hands-on IT support for growing businesses.</p>
  </div>
  <div class="foot"><span>{c['websiteDisplay']}</span><span>{b['cityCountry']}</span></div>
</body></html>"""
        p = out / f"og-image-{mode}-1200x630.png"
        render_html_to_png(og_html, p, 1200, 630)
        generated.append(p)

        # 2e. Announcement Square Post (1080x1080)
        ann_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1080px; height: 1080px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; padding: 84px; display: flex; flex-direction: column; justify-content: space-between; }}
.stripe {{ position: absolute; top: 0; left: 0; right: 0; height: 14px; background: linear-gradient(90deg, #18A4E0, #FF7A1C); }}
.ring {{ position: absolute; right: -160px; top: -120px; width: 520px; height: 520px; border-radius: 50%; border: 42px solid rgba(24,164,224,{t['ring_op']}); }}
.top {{ position: relative; z-index: 2; display: flex; justify-content: space-between; align-items: center; }}
.top img {{ height: 84px; }}
.pill {{ padding: 12px 24px; border-radius: 999px; background: rgba(255,122,28,0.16); border: 2px solid #FF7A1C; color: {t['orange_t']}; font-size: 18px; font-weight: 800; letter-spacing: 0.12em; text-transform: uppercase; }}
.mid {{ position: relative; z-index: 2; }}
.mid h1 {{ font-size: 82px; font-weight: 800; line-height: 1.05; letter-spacing: -0.03em; }}
.mid h1 span {{ color: #18A4E0; }}
.mid p {{ font-size: 30px; color: {t['sub']}; margin-top: 28px; line-height: 1.48; max-width: 820px; }}
.foot {{ position: relative; z-index: 2; padding-top: 32px; border-top: 2px solid {t['border']}; display: flex; justify-content: space-between; align-items: center; font-size: 24px; font-weight: 700; color: {t['cyan_t']}; }}
</style></head><body>
  <div class="stripe"></div><div class="ring"></div>
  <div class="top"><img src="{t['logo_h']}" alt="IDSL"><div class="pill">Announcement</div></div>
  <div class="mid">
    <h1>Custom software, <span>zero guesswork.</span></h1>
    <p>From fast business websites to end-to-end workflow automation — our Dhaka engineers partner with you every step of the way.</p>
  </div>
  <div class="foot"><span>{c['websiteDisplay']}</span><span>{b['tagline']}</span></div>
</body></html>"""
        p = out / f"post-announcement-{mode}-1080x1080.png"
        render_html_to_png(ann_html, p, 1080, 1080)
        generated.append(p)

        # 2f. Case Study / Service Carousel Card (1080x1350 — 4:5 IG/LinkedIn Portrait)
        cs_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1080px; height: 1350px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; padding: 80px; display: flex; flex-direction: column; justify-content: space-between; }}
.top {{ display: flex; justify-content: space-between; align-items: center; }}
.top img {{ height: 76px; }}
.tag {{ font-size: 18px; font-weight: 800; letter-spacing: 0.14em; text-transform: uppercase; color: {t['cyan_t']}; }}
.mid h1 {{ font-size: 72px; font-weight: 800; line-height: 1.08; letter-spacing: -0.025em; }}
.mid h1 span {{ color: #FF7A1C; }}
.cards {{ display: flex; flex-direction: column; gap: 22px; margin-top: 38px; }}
.card {{ background: {t['panel']}; border: 2px solid {t['border']}; border-radius: 22px; padding: 30px 34px; display: flex; gap: 24px; align-items: flex-start; }}
.num {{ font-size: 24px; font-weight: 800; color: #FF7A1C; min-width: 44px; }}
.ct {{ font-size: 28px; font-weight: 800; }}
.cd {{ font-size: 21px; color: {t['sub']}; margin-top: 6px; line-height: 1.45; }}
.foot {{ display: flex; justify-content: space-between; align-items: center; padding-top: 28px; border-top: 2px solid {t['border']}; font-size: 22px; font-weight: 700; color: {t['sub']}; }}
.foot b {{ color: {t['cyan_t']}; }}
</style></head><body>
  <div class="top"><img src="{t['logo_h']}" alt="IDSL"><div class="tag">How We Deliver</div></div>
  <div class="mid">
    <h1>Three steps from <span>bottleneck</span> to shipped.</h1>
    <div class="cards">
      <div class="card"><div class="num">01</div><div><div class="ct">Diagnose Together</div><div class="cd">We map your real workflow, pain points, and goals — no bloated jargon.</div></div></div>
      <div class="card"><div class="num">02</div><div><div class="ct">Build &amp; Automate</div><div class="cd">Clean full-stack code, reliable APIs, and weekly transparent demos.</div></div></div>
      <div class="card"><div class="num">03</div><div><div class="ct">Support Long-Term</div><div class="cd">Monitoring, training, and responsive Dhaka engineers whenever you need us.</div></div></div>
    </div>
  </div>
  <div class="foot"><span>Swipe for results →</span><b>{c['websiteDisplay']}</b></div>
</body></html>"""
        p = out / f"post-case-study-{mode}-1080x1350.png"
        render_html_to_png(cs_html, p, 1080, 1350)
        generated.append(p)

        # 2g. We're Hiring Engineers Post (1080x1080)
        hire_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1080px; height: 1080px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; padding: 84px; display: flex; flex-direction: column; justify-content: space-between; }}
.top {{ display: flex; justify-content: space-between; align-items: center; }}
.top img {{ height: 80px; }}
.open {{ padding: 12px 24px; border-radius: 999px; background: #FF7A1C; color: #0E2148; font-size: 18px; font-weight: 800; letter-spacing: 0.1em; text-transform: uppercase; }}
.mid h1 {{ font-size: 86px; font-weight: 800; line-height: 1.03; letter-spacing: -0.03em; }}
.mid h1 span {{ color: #18A4E0; }}
.roles {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 38px; }}
.role {{ background: {t['panel']}; border: 2px solid {t['border']}; border-radius: 18px; padding: 24px 26px; font-size: 24px; font-weight: 800; }}
.role small {{ display: block; font-size: 17px; font-weight: 600; color: {t['sub']}; margin-top: 6px; }}
.foot {{ display: flex; justify-content: space-between; align-items: center; font-size: 23px; font-weight: 700; color: {t['cyan_t']}; }}
</style></head><body>
  <div class="top"><img src="{t['logo_h']}" alt="IDSL"><div class="open">We’re Hiring</div></div>
  <div class="mid">
    <h1>Build real software <span>with us.</span></h1>
    <div class="roles">
      <div class="role">Full-Stack Engineer<small>TypeScript · React · Node / Python</small></div>
      <div class="role">Automation Engineer<small>APIs · Workflows · AI Tooling</small></div>
      <div class="role">UI/UX Designer<small>Design Systems · Web &amp; Mobile</small></div>
      <div class="role">IT Support Specialist<small>Cloud · Networks · Client Care</small></div>
    </div>
  </div>
  <div class="foot"><span>Send CV → {c['email']}</span><span>{b['cityCountry']}</span></div>
</body></html>"""
        p = out / f"post-hiring-{mode}-1080x1080.png"
        render_html_to_png(hire_html, p, 1080, 1080)
        generated.append(p)

        # 2h. Vertical Story / WhatsApp Status (1080x1920)
        story_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1080px; height: 1920px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; padding: 220px 88px 260px; display: flex; flex-direction: column; justify-content: space-between; align-items: center; text-align: center; }}
.ring {{ position: absolute; width: 920px; height: 920px; border-radius: 50%; border: 3px dashed rgba(24,164,224,{'0.16' if t['is_dark'] else '0.14'}); top: 50%; left: 50%; transform: translate(-50%,-50%); }}
.logo {{ height: 240px; position: relative; z-index: 2; }}
.hero {{ position: relative; z-index: 2; }}
.kicker {{ font-size: 24px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase; color: {t['cyan_t']}; }}
.hero h1 {{ font-size: 86px; font-weight: 800; line-height: 1.08; letter-spacing: -0.025em; margin-top: 24px; }}
.hero h1 span {{ color: #FF7A1C; }}
.hero p {{ font-size: 32px; color: {t['sub']}; margin-top: 28px; line-height: 1.48; }}
.cta {{ position: relative; z-index: 2; padding: 28px 54px; border-radius: 999px; background: #FF7A1C; color: #0E2148; font-size: 30px; font-weight: 800; }}
</style></head><body>
  <div class="ring"></div>
  <img class="logo" src="{t['logo_st']}" alt="IDSL">
  <div class="hero">
    <div class="kicker">Software &amp; Automation</div>
    <h1>Ready to upgrade your <span>business tech?</span></h1>
    <p>Websites, custom software &amp; dependable support — built in Dhaka.</p>
  </div>
  <div class="cta">DM us or visit {c['websiteDisplay']}</div>
</body></html>"""
        p = out / f"story-template-{mode}-1080x1920.png"
        render_html_to_png(story_html, p, 1080, 1920)
        generated.append(p)

        # 2i. YouTube Video Thumbnail Template (1280x720)
        yt_thumb = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1280px; height: 720px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; padding: 64px 74px; display: flex; flex-direction: column; justify-content: space-between; }}
.stripe {{ position: absolute; left: 0; top: 0; bottom: 0; width: 18px; background: #FF7A1C; }}
.sym-big {{ position: absolute; right: 56px; top: 50%; transform: translateY(-50%); width: 340px; opacity: {'0.95' if t['is_dark'] else '0.92'}; }}
.top {{ position: relative; z-index: 2; display: flex; align-items: center; gap: 20px; }}
.ep {{ padding: 10px 22px; border-radius: 10px; background: #FF7A1C; color: #0E2148; font-size: 20px; font-weight: 800; letter-spacing: 0.08em; text-transform: uppercase; }}
.ch {{ font-size: 22px; font-weight: 800; color: {t['cyan_t']}; letter-spacing: 0.06em; }}
.title {{ position: relative; z-index: 2; max-width: 760px; font-size: 76px; font-weight: 800; line-height: 1.05; letter-spacing: -0.03em; }}
.title span {{ color: #18A4E0; }}
.foot {{ position: relative; z-index: 2; display: flex; align-items: center; gap: 24px; }}
.foot img {{ height: 64px; }}
</style></head><body>
  <div class="stripe"></div>
  <img class="sym-big" src="{t['sym']}" alt="">
  <div class="top"><div class="ep">Tech Breakdown</div><div class="ch">IDSL ENGINEERING</div></div>
  <div class="title">Automate Your Workflow in <span>10 Minutes</span></div>
  <div class="foot"><img src="{t['logo_h']}" alt="IDSL"></div>
</body></html>"""
        p = out / f"youtube-thumbnail-{mode}-1280x720.png"
        render_html_to_png(yt_thumb, p, 1280, 720)
        generated.append(p)

        # 2j. Virtual Meeting Background (Zoom / Google Meet / Teams — 1920x1080)
        meet_html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
{ff}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ width: 1920px; height: 1080px; overflow: hidden; font-family: 'Manrope', sans-serif; background: {t['bg_grad']}; color: {t['ink']}; position: relative; }}
.grid {{ position: absolute; inset: 0; background-image: radial-gradient(rgba(24,164,224,{'0.10' if t['is_dark'] else '0.09'}) 1.5px, transparent 1.5px); background-size: 48px 48px; }}
.arc-l {{ position: absolute; left: -240px; bottom: -240px; width: 760px; height: 760px; border-radius: 50%; border: 54px solid rgba(24,164,224,{'0.08' if t['is_dark'] else '0.07'}); }}
.arc-r {{ position: absolute; right: -220px; top: -220px; width: 680px; height: 680px; border-radius: 50%; border: 44px solid rgba(255,122,28,{'0.08' if t['is_dark'] else '0.06'}); }}
.tl {{ position: absolute; top: 56px; left: 72px; height: 78px; }}
.tr {{ position: absolute; top: 68px; right: 76px; font-size: 20px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: {t['cyan_t']}; opacity: 0.85; }}
.bl {{ position: absolute; bottom: 52px; left: 76px; font-size: 19px; font-weight: 600; color: {t['sub']}; opacity: 0.85; }}
.stripe {{ position: absolute; bottom: 0; left: 0; right: 0; height: 8px; background: linear-gradient(90deg, #0E2148, #18A4E0, #FF7A1C); }}
</style></head><body>
  <div class="grid"></div><div class="arc-l"></div><div class="arc-r"></div><div class="stripe"></div>
  <img class="tl" src="{t['logo_h']}" alt="IDSL">
  <div class="tr">{c['websiteDisplay']}</div>
  <div class="bl">{b['tagline']}</div>
</body></html>"""
        p = out / f"meeting-bg-{mode}-1920x1080.png"
        render_html_to_png(meet_html, p, 1920, 1080)
        generated.append(p)

    return generated


if __name__ == "__main__":
    files = build_social_kit()
    print(f"Generated {len(files)} social-kit files.")
