"""Generate IDSL Communications & Developer Assets (Light & Dark Email Signatures, Transactional Email, 8-Slide Pitch Decks, GitHub Pack)."""
from __future__ import annotations

from pathlib import Path
from urllib.parse import quote

from common import (
    BRAND_KIT,
    font_face_css,
    load_config,
    render_html_to_pdf,
    svg_data_uri,
    svg_inner_and_viewbox,
)


def build_comms_dev() -> list[Path]:
    cfg = load_config()
    out = BRAND_KIT / "comms-and-dev"
    out.mkdir(parents=True, exist_ok=True)
    generated: list[Path] = []

    b = cfg["brand"]
    c = cfg["contact"]
    p = cfg["samplePerson"]
    svcs = cfg["services"]
    ff = font_face_css(relative_to=out)

    logo_h_color = svg_data_uri("idsl-horizontal-color.svg")
    logo_h_dark = svg_data_uri("idsl-horizontal-on-dark.svg")
    logo_ht_color = svg_data_uri("idsl-horizontal-tagline-color.svg")
    logo_ht_dark = svg_data_uri("idsl-horizontal-tagline-on-dark.svg")
    sym_color = svg_data_uri("idsl-symbol-color.svg")
    sym_dark = svg_data_uri("idsl-symbol-on-dark.svg")

    # ------------------------------------------------------------------
    # 1. Email Signatures (Light & Dark editions — table-based inline CSS)
    # ------------------------------------------------------------------
    for mode in ("light", "dark"):
        is_dark = mode == "dark"
        bg = "#0E2148" if is_dark else "#FFFFFF"
        border = "#243F78" if is_dark else "#D8E1EC"
        ink = "#FFFFFF" if is_dark else "#0E2148"
        sub = "#CBD5E1" if is_dark else "#475569"
        cyan = "#38BDF8" if is_dark else "#0369A1"
        orange = "#FF8F3F" if is_dark else "#C2410C"
        sym_u = sym_dark if is_dark else sym_color

        sig_html = f"""<!doctype html>
<html>
<head><meta charset="utf-8"><title>IDSL Email Signature ({mode.title()} Mode)</title></head>
<body style="margin:24px;background:{'#081226' if is_dark else '#F1F5F9'};font-family:'Manrope',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;">
<!-- Copy everything inside the table below into Gmail / Outlook / Apple Mail signature settings -->
<table cellpadding="0" cellspacing="0" border="0" style="background:{bg};border:1px solid {border};border-radius:12px;padding:18px 22px;max-width:540px;font-family:'Manrope',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;">
  <tr>
    <td style="padding-right:18px;border-right:3px solid #18A4E0;vertical-align:middle;">
      <img src="{sym_u}" alt="IDSL" width="64" height="64" style="display:block;border:0;">
    </td>
    <td style="padding-left:18px;vertical-align:middle;">
      <div style="font-size:17px;font-weight:800;color:{ink};line-height:1.2;">{p['name']}</div>
      <div style="font-size:12.5px;font-weight:700;color:{orange};margin-top:2px;">{p['role']}</div>
      <div style="font-size:12.5px;font-weight:700;color:{ink};margin-top:5px;">{b['shortName']} · <span style="font-weight:500;color:{sub};">{b['fullName']}</span></div>
      <div style="font-size:11.5px;color:{sub};margin-top:7px;line-height:1.55;">
        <a href="mailto:{p['email']}" style="color:{cyan};text-decoration:none;font-weight:600;">{p['email']}</a><br>
        <a href="{c['whatsappUrl']}" style="color:{cyan};text-decoration:none;font-weight:600;">{c['phoneWhatsApp']}</a><br>
        <a href="{c['website']}" style="color:{cyan};text-decoration:none;font-weight:600;">{c['websiteDisplay']}</a>
        &nbsp;·&nbsp; {b['cityCountry']}
      </div>
      <div style="margin-top:8px;padding-top:7px;border-top:1px solid {border};font-size:11px;font-weight:700;color:{cyan};letter-spacing:0.03em;">
        {b['tagline']}
      </div>
    </td>
  </tr>
</table>
</body>
</html>"""
        p_sig = out / f"email-signature-{mode}.html"
        p_sig.write_text(sig_html, encoding="utf-8")
        generated.append(p_sig)

    # ------------------------------------------------------------------
    # 2. Responsive Dual-Mode Transactional Email Template (Light + Dark)
    # ------------------------------------------------------------------
    tx_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<title>Welcome to Isaac Digital Solution Lab (IDSL)</title>
<style>
  :root {{ color-scheme: light dark; supported-color-schemes: light dark; }}
  body {{ margin: 0; padding: 0; background-color: #F1F5F9; font-family: 'Manrope', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; color: #0E2148; }}
  .card {{ background-color: #FFFFFF; border: 1px solid #D8E1EC; }}
  .muted-box {{ background-color: #F7F8FA; border: 1px solid #D8E1EC; }}
  .ink {{ color: #0E2148 !important; }}
  .sub {{ color: #475569 !important; }}
  .logo-dark {{ display: none !important; }}
  .logo-light {{ display: inline-block !important; }}
  @media (prefers-color-scheme: dark) {{
    body {{ background-color: #081226 !important; color: #F8FAFC !important; }}
    .card {{ background-color: #0E2148 !important; border-color: #243F78 !important; }}
    .muted-box {{ background-color: #152D5E !important; border-color: #243F78 !important; }}
    .ink {{ color: #F8FAFC !important; }}
    .sub {{ color: #CBD5E1 !important; }}
    .logo-light {{ display: none !important; }}
    .logo-dark {{ display: inline-block !important; }}
  }}
</style>
</head>
<body>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="padding:32px 16px;">
  <tr>
    <td align="center">
      <table role="presentation" class="card" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;border-radius:16px;overflow:hidden;">
        <tr><td style="height:6px;background:linear-gradient(90deg,#0E2148 0%,#18A4E0 68%,#FF7A1C 100%);"></td></tr>
        <tr>
          <td style="padding:28px 34px 20px;">
            <img class="logo-light" src="{logo_h_color}" alt="IDSL" height="44" style="height:44px;border:0;">
            <img class="logo-dark" src="{logo_h_dark}" alt="IDSL" height="44" style="height:44px;border:0;display:none;">
          </td>
        </tr>
        <tr>
          <td style="padding:4px 34px 28px;">
            <h1 class="ink" style="margin:0 0 12px;font-size:24px;font-weight:800;line-height:1.25;">Your project workspace is ready.</h1>
            <p class="sub" style="margin:0 0 18px;font-size:15px;line-height:1.65;">
              Hi {{client_name}}, welcome to <strong>Isaac Digital Solution Lab (IDSL)</strong>. Your engineering kickoff checklist, milestone tracker, and direct support channel are now active.
            </p>
            <table role="presentation" class="muted-box" width="100%" cellpadding="0" cellspacing="0" style="border-radius:12px;margin:18px 0;">
              <tr>
                <td style="padding:16px 20px;font-size:13.5px;line-height:1.6;" class="sub">
                  <strong class="ink">Project Reference:</strong> IDSL-2026-PORTAL<br>
                  <strong class="ink">Dedicated Engineer:</strong> {p['name']}<br>
                  <strong class="ink">Direct Support:</strong> <a href="mailto:{c['supportEmail']}" style="color:#18A4E0;text-decoration:none;font-weight:700;">{c['supportEmail']}</a>
                </td>
              </tr>
            </table>
            <table role="presentation" cellpadding="0" cellspacing="0" style="margin:24px 0 8px;">
              <tr>
                <td style="background:#FF7A1C;border-radius:999px;">
                  <a href="{c['website']}" style="display:inline-block;padding:13px 28px;color:#0E2148;font-size:14.5px;font-weight:800;text-decoration:none;">Open Client Portal →</a>
                </td>
              </tr>
            </table>
          </td>
        </tr>
        <tr>
          <td style="padding:18px 34px;border-top:1px solid #243F78;font-size:12px;line-height:1.6;" class="sub">
            <strong class="ink">{b['fullName']}</strong> · {b['location']}<br>
            {c['websiteDisplay']} · {b['tagline']}
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
</body>
</html>"""
    p_tx = out / "email-transactional-template.html"
    p_tx.write_text(tx_html, encoding="utf-8")
    generated.append(p_tx)

    # ------------------------------------------------------------------
    # 3. Company Profile / Pitch Deck (8 Slides, 1920x1080 — Dark & Light PDF + Interactive HTML)
    # ------------------------------------------------------------------
    for mode in ("dark", "light"):
        is_dark = mode == "dark"
        bg = "#081226" if is_dark else "#FFFFFF"
        bg_slide = (
            "radial-gradient(circle at 84% 20%, #17346E 0%, #0E2148 52%, #081226 100%)"
            if is_dark
            else "radial-gradient(circle at 86% 18%, #E9F5FD 0%, #F8FAFC 52%, #FFFFFF 100%)"
        )
        card = "rgba(21,45,94,0.82)" if is_dark else "#FFFFFF"
        border = "#243F78" if is_dark else "#D8E1EC"
        ink = "#FFFFFF" if is_dark else "#0E2148"
        sub = "#CBD5E1" if is_dark else "#475569"
        cyan = "#38BDF8" if is_dark else "#0369A1"
        orange = "#FF8F3F" if is_dark else "#C2410C"
        logo_h = logo_h_dark if is_dark else logo_h_color
        logo_ht = logo_ht_dark if is_dark else logo_ht_color
        sym = sym_dark if is_dark else sym_color

        svc_cards = "".join(
            f"""<div class="card">
              <div class="bar {'orange' if i == 1 else ''}"></div>
              <div class="num">{s['num']}</div>
              <h3>{s['title']}</h3>
              <p>{s['short']}</p>
            </div>"""
            for i, s in enumerate(svcs)
        )

        deck_html = f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>IDSL Company Profile &amp; Pitch Deck ({mode.title()} Mode)</title>
<style>
{ff}
@page {{ size: 1920px 1080px; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ font-family: 'Manrope', sans-serif; background: {bg}; color: {ink}; }}
.slide {{
  width: 1920px; height: 1080px; position: relative; overflow: hidden;
  background: {bg_slide}; padding: 84px 108px 72px;
  display: flex; flex-direction: column; justify-content: space-between;
  page-break-after: always; break-after: page;
}}
.slide:last-child {{ page-break-after: auto; break-after: auto; }}
.stripe {{ position: absolute; left: 0; bottom: 0; right: 0; height: 10px; background: linear-gradient(90deg, #0E2148 0%, #18A4E0 68%, #FF7A1C 100%); }}
.ring {{ position: absolute; right: -220px; top: -180px; width: 760px; height: 760px; border-radius: 50%; border: 54px solid rgba(24,164,224,{'0.08' if is_dark else '0.07'}); pointer-events: none; }}
.s-head {{ display: flex; justify-content: space-between; align-items: center; position: relative; z-index: 2; }}
.s-head img {{ height: 62px; }}
.s-num {{ font-size: 18px; font-weight: 800; letter-spacing: 0.14em; color: {cyan}; text-transform: uppercase; }}
.kicker {{ font-size: 20px; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase; color: {orange}; margin-bottom: 16px; }}
h1 {{ font-size: 80px; font-weight: 800; line-height: 1.06; letter-spacing: -0.03em; max-width: 1380px; }}
h1 span {{ color: #18A4E0; }}
h2 {{ font-size: 58px; font-weight: 800; line-height: 1.1; letter-spacing: -0.025em; }}
h2 span {{ color: #FF7A1C; }}
.lead {{ font-size: 28px; color: {sub}; line-height: 1.5; max-width: 1120px; margin-top: 22px; }}
.grid-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; position: relative; z-index: 2; }}
.grid-4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 26px; position: relative; z-index: 2; }}
.grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 36px; position: relative; z-index: 2; }}
.card {{
  background: {card}; border: 2px solid {border}; border-radius: 22px; padding: 38px 36px;
}}
.card .bar {{ width: 54px; height: 6px; border-radius: 99px; background: #18A4E0; margin-bottom: 22px; }}
.card .bar.orange {{ background: #FF7A1C; }}
.card .num {{ font-size: 22px; font-weight: 800; color: {cyan}; margin-bottom: 10px; }}
.card h3 {{ font-size: 30px; font-weight: 800; margin-bottom: 14px; }}
.card p {{ font-size: 22px; color: {sub}; line-height: 1.5; }}
.stat {{ font-size: 56px; font-weight: 800; color: #FF7A1C; letter-spacing: -0.02em; }}
.s-foot {{ display: flex; justify-content: space-between; font-size: 18px; color: {sub}; font-weight: 600; position: relative; z-index: 2; }}
.cover-hero {{ position: relative; z-index: 2; }}
.cover-logo {{ height: 150px; margin-bottom: 42px; }}
.sym-water {{ position: absolute; right: 110px; bottom: 130px; width: 320px; opacity: {'0.16' if is_dark else '0.12'}; }}
.pill-row {{ display: flex; flex-wrap: wrap; gap: 14px; margin-top: 28px; }}
.pill {{ padding: 12px 24px; border-radius: 999px; background: {card}; border: 2px solid {border}; font-size: 20px; font-weight: 700; color: {ink}; }}
.cta-box {{ background: #0E2148; color: #FFFFFF; border: 2px solid #243F78; border-radius: 26px; padding: 48px 54px; display: flex; justify-content: space-between; align-items: center; }}
.cta-box .big {{ font-size: 40px; font-weight: 800; }}
.cta-box .sm {{ font-size: 22px; color: #CBD5E1; margin-top: 10px; }}
.cta-btn {{ padding: 20px 38px; border-radius: 999px; background: #FF7A1C; color: #0E2148; font-size: 24px; font-weight: 800; }}
</style>
</head>
<body>

  <!-- Slide 1: Cover -->
  <section class="slide">
    <div class="ring"></div><img class="sym-water" src="{sym}" alt=""><div class="stripe"></div>
    <div class="s-head"><div class="s-num">Company Profile · 2026</div><div class="s-num">{mode.title()} Edition</div></div>
    <div class="cover-hero">
      <img class="cover-logo" src="{logo_ht}" alt="IDSL">
      <h1>Software, automation &amp; IT support built <span>side by side.</span></h1>
      <p class="lead">Approachable Dhaka engineers turning complex business bottlenecks into clean, dependable software.</p>
    </div>
    <div class="s-foot"><span>{b['location']}</span><span>{c['websiteDisplay']} · {c['email']}</span></div>
  </section>

  <!-- Slide 2: About IDSL -->
  <section class="slide">
    <div class="ring"></div><div class="stripe"></div>
    <div class="s-head"><img src="{logo_h}" alt="IDSL"><div class="s-num">01 / Who We Are</div></div>
    <div>
      <div class="kicker">About Isaac Digital Solution Lab</div>
      <h2>One technical partner from <span>first idea</span> to daily operations.</h2>
      <p class="lead">IDSL serves Bangladeshi SMEs, startups, and global teams that want reliable engineering without agency bloat or cold handoffs.</p>
    </div>
    <div class="grid-3">
      <div class="card"><div class="stat">100%</div><h3>Hands-On Ownership</h3><p>Direct collaboration with the engineers building your product — never lost in translation.</p></div>
      <div class="card"><div class="stat">360°</div><h3>Continuous Cycle</h3><p>Like our Orbital Swirl mark, we stay in the loop from architecture to post-launch care.</p></div>
      <div class="card"><div class="stat">BD +</div><h3>Local Roots, Modern Stack</h3><p>Based in Dhaka with clean international engineering practices, documentation, and SLAs.</p></div>
    </div>
    <div class="s-foot"><span>{b['fullName']}</span><span>02 / 08</span></div>
  </section>

  <!-- Slide 3: The Problem & Promise -->
  <section class="slide">
    <div class="ring"></div><div class="stripe"></div>
    <div class="s-head"><img src="{logo_h}" alt="IDSL"><div class="s-num">02 / Why IDSL</div></div>
    <div>
      <div class="kicker">The Problem We Fix</div>
      <h2>Great businesses stall on <span>fragile tech</span> &amp; manual work.</h2>
    </div>
    <div class="grid-2">
      <div class="card">
        <div class="bar orange"></div>
        <h3>What Usually Goes Wrong</h3>
        <p>Slow websites that lose leads, disconnected spreadsheets, repetitive manual data entry, and vendors who disappear right after delivery.</p>
      </div>
      <div class="card">
        <div class="bar"></div>
        <h3>The IDSL Promise</h3>
        <p><strong>“{b['tagline']}”</strong> — Clear scope, weekly working demos, maintainable source code you own, and responsive support long after launch.</p>
      </div>
    </div>
    <div class="s-foot"><span>{b['fullName']}</span><span>03 / 08</span></div>
  </section>

  <!-- Slide 4: Core Services -->
  <section class="slide">
    <div class="ring"></div><div class="stripe"></div>
    <div class="s-head"><img src="{logo_h}" alt="IDSL"><div class="s-num">03 / Capabilities</div></div>
    <div>
      <div class="kicker">What We Build</div>
      <h2>Three pillars of <span>practical engineering.</span></h2>
    </div>
    <div class="grid-3">{svc_cards}</div>
    <div class="s-foot"><span>{b['fullName']}</span><span>04 / 08</span></div>
  </section>

  <!-- Slide 5: Delivery Process -->
  <section class="slide">
    <div class="ring"></div><div class="stripe"></div>
    <div class="s-head"><img src="{logo_h}" alt="IDSL"><div class="s-num">04 / Methodology</div></div>
    <div>
      <div class="kicker">How We Work Together</div>
      <h2>A transparent <span>4-step delivery loop.</span></h2>
    </div>
    <div class="grid-4">
      <div class="card"><div class="num">01</div><h3>Discover</h3><p>Audit your workflow, goals, and constraints in plain language.</p></div>
      <div class="card"><div class="num">02</div><h3>Architect</h3><p>Clickable wireframes, clear milestones, and fixed transparent scope.</p></div>
      <div class="card"><div class="num">03</div><h3>Build &amp; Ship</h3><p>Iterative weekly builds tested on real devices and staging servers.</p></div>
      <div class="card"><div class="num">04</div><h3>Support</h3><p>Training, monitoring, updates, and rapid issue resolution.</p></div>
    </div>
    <div class="s-foot"><span>{b['fullName']}</span><span>05 / 08</span></div>
  </section>

  <!-- Slide 6: Tech Stack -->
  <section class="slide">
    <div class="ring"></div><div class="stripe"></div>
    <div class="s-head"><img src="{logo_h}" alt="IDSL"><div class="s-num">05 / Engineering Stack</div></div>
    <div>
      <div class="kicker">Modern, Maintainable Technology</div>
      <h2>Battle-tested tools chosen for <span>speed &amp; longevity.</span></h2>
      <div class="pill-row">
        <div class="pill">TypeScript &amp; React / Next.js</div>
        <div class="pill">Node.js &amp; Python / FastAPI</div>
        <div class="pill">PostgreSQL &amp; Redis</div>
        <div class="pill">Cloudflare &amp; AWS / Linux</div>
        <div class="pill">REST &amp; Webhook Automation</div>
        <div class="pill">AI Workflows &amp; Internal Agents</div>
        <div class="pill">bKash / SSLCommerz / Stripe</div>
        <div class="pill">CI/CD &amp; Automated Backups</div>
      </div>
    </div>
    <div class="grid-3">
      <div class="card"><div class="bar"></div><h3>Clean Ownership</h3><p>Git repositories, documentation, and deployment scripts handed over cleanly.</p></div>
      <div class="card"><div class="bar orange"></div><h3>Security First</h3><p>HTTPS, role-based access control, encrypted backups, and audit logs by default.</p></div>
      <div class="card"><div class="bar"></div><h3>Bilingual Ready</h3><p>Full English &amp; Bangla (UTF-8) UI, invoices, and local payment integrations.</p></div>
    </div>
    <div class="s-foot"><span>{b['fullName']}</span><span>06 / 08</span></div>
  </section>

  <!-- Slide 7: Engagement Models -->
  <section class="slide">
    <div class="ring"></div><div class="stripe"></div>
    <div class="s-head"><img src="{logo_h}" alt="IDSL"><div class="s-num">06 / Working With Us</div></div>
    <div>
      <div class="kicker">Flexible Engagement Models</div>
      <h2>Structured around your <span>stage &amp; budget.</span></h2>
    </div>
    <div class="grid-3">
      <div class="card"><div class="bar"></div><div class="num">MODEL A</div><h3>Fixed-Scope Build</h3><p>Best for company websites, portals, and well-defined MVPs with clear milestone payments.</p></div>
      <div class="card"><div class="bar orange"></div><div class="num">MODEL B</div><h3>Automation Sprint</h3><p>Rapid 2–4 week engagements connecting your billing, CRM, inventory, and reporting workflows.</p></div>
      <div class="card"><div class="bar"></div><div class="num">MODEL C</div><h3>Monthly Tech Partner</h3><p>Ongoing maintenance, feature iterations, server care, and priority IT support retainer.</p></div>
    </div>
    <div class="s-foot"><span>{b['fullName']}</span><span>07 / 08</span></div>
  </section>

  <!-- Slide 8: Contact -->
  <section class="slide">
    <div class="ring"></div><img class="sym-water" src="{sym}" alt=""><div class="stripe"></div>
    <div class="s-head"><img src="{logo_h}" alt="IDSL"><div class="s-num">07 / Let’s Talk</div></div>
    <div>
      <div class="kicker">Ready When You Are</div>
      <h1>{b['tagline']}</h1>
      <p class="lead">Book a 20-minute discovery call or visit our Dhaka office — let’s map out your next build.</p>
    </div>
    <div class="cta-box">
      <div>
        <div class="big" style="font-size:32px">{c['phoneWhatsApp']}</div>
        <div class="sm">{c['email']} · {b['location']}</div>
      </div>
      <div class="cta-btn">Start a Project →</div>
    </div>
    <div class="s-foot"><span>{b['fullName']}</span><span>08 / 08</span></div>
  </section>

</body>
</html>"""
        p_dh = out / f"company-profile-deck-{mode}.html"
        p_dp = out / f"company-profile-deck-{mode}.pdf"
        p_dh.write_text(deck_html, encoding="utf-8")
        render_html_to_pdf(p_dh, p_dp)
        generated.extend([p_dh, p_dp])

    # ------------------------------------------------------------------
    # 4. GitHub README Headers (Light + Dark pure SVG + adaptive Markdown snippet)
    # ------------------------------------------------------------------
    for mode in ("light", "dark"):
        is_dark = mode == "dark"
        bg = "#0D1117" if is_dark else "#FFFFFF"
        bg2 = "#0E2148" if is_dark else "#F6F8FA"
        border = "#243F78" if is_dark else "#D8E1EC"
        sub = "#CBD5E1" if is_dark else "#475569"
        cyan = "#38BDF8" if is_dark else "#0369A1"
        logo_file = "idsl-horizontal-tagline-on-dark.svg" if is_dark else "idsl-horizontal-tagline-color.svg"
        _, logo_in = svg_inner_and_viewbox(logo_file)

        gh_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 280" width="1200" height="280">
  <defs>
    <linearGradient id="bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg2}"/>
      <stop offset="100%" stop-color="{bg}"/>
    </linearGradient>
    <linearGradient id="bar-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0E2148"/>
      <stop offset="68%" stop-color="#18A4E0"/>
      <stop offset="100%" stop-color="#FF7A1C"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="278" rx="18" fill="url(#bg-{mode})" stroke="{border}" stroke-width="2"/>
  <circle cx="1090" cy="40" r="155" fill="none" stroke="#18A4E0" stroke-opacity="0.12" stroke-width="20"/>
  <rect x="1" y="272" width="1198" height="7" rx="3" fill="url(#bar-{mode})"/>
  <g transform="translate(56 44) scale(0.75)">
    {logo_in}
  </g>
  <line x1="650" y1="68" x2="650" y2="212" stroke="{border}" stroke-width="2"/>
  <text x="688" y="114" fill="#FF7A1C" font-family="Manrope, -apple-system, Segoe UI, sans-serif" font-size="16" font-weight="800" letter-spacing="2.5">SOFTWARE · AUTOMATION · SUPPORT</text>
  <text x="688" y="156" fill="{'#FFFFFF' if is_dark else '#0E2148'}" font-family="Manrope, -apple-system, Segoe UI, sans-serif" font-size="27" font-weight="800">Reliable code built together.</text>
  <text x="688" y="192" fill="{cyan}" font-family="Manrope, -apple-system, Segoe UI, sans-serif" font-size="18" font-weight="700">{c['websiteDisplay']}  ·  {b['cityCountry']}</text>
  <text x="688" y="218" fill="{sub}" font-family="Manrope, -apple-system, Segoe UI, sans-serif" font-size="14" font-weight="600">{c['email']}</text>
</svg>
"""
        p_gh = out / f"github-readme-header-{mode}.svg"
        p_gh.write_text(gh_svg, encoding="utf-8")
        generated.append(p_gh)

    email_q = quote(c["email"], safe="")
    gh_md = f"""# GitHub Organization / Repository README Brand Snippet

Drop this adaptive `<picture>` block at the top of your `README.md` — GitHub automatically swaps between **Dark** and **Light** banners to match each reader's theme!

```markdown
<p align="center">
  <a href="{c['website']}">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./final-assets/outputs/comms-and-dev/github-readme-header-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./final-assets/outputs/comms-and-dev/github-readme-header-light.svg">
      <img alt="Isaac Digital Solution Lab (IDSL)" src="./final-assets/outputs/comms-and-dev/github-readme-header-light.svg" width="100%">
    </picture>
  </a>
</p>

<p align="center">
  <a href="{c['website']}"><img src="https://img.shields.io/badge/Website-{quote(c['websiteDisplay'], safe='')}-0E2148?style=for-the-badge" alt="Website"></a>
  <a href="mailto:{c['email']}"><img src="https://img.shields.io/badge/Email-{email_q}-18A4E0?style=for-the-badge" alt="Email"></a>
  <a href="{c['website']}"><img src="https://img.shields.io/badge/Dhaka-Bangladesh-FF7A1C?style=for-the-badge" alt="Dhaka, Bangladesh"></a>
</p>
```
"""
    p_ghmd = out / "github-profile-readme-snippet.md"
    p_ghmd.write_text(gh_md, encoding="utf-8")
    generated.append(p_ghmd)

    return generated


if __name__ == "__main__":
    files = build_comms_dev()
    print(f"Generated {len(files)} comms-and-dev files.")
