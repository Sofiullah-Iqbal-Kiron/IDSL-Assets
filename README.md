<p align="center">
  <a href="./final-assets/outputs/index.html">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./final-assets/outputs/comms-and-dev/github-readme-header-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="./final-assets/outputs/comms-and-dev/github-readme-header-light.svg">
      <img alt="Isaac Digital Solution Lab (IDSL)" src="./final-assets/outputs/comms-and-dev/github-readme-header-light.svg" width="100%">
    </picture>
  </a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Brand%20Identity-Orbital%20Swirl%20%2B%20Spark--S-0E2148?style=for-the-badge" alt="Brand Identity">
  <img src="https://img.shields.io/badge/Modes-Light%20%26%20Dark-18A4E0?style=for-the-badge" alt="Light and Dark Modes">
  <img src="https://img.shields.io/badge/Location-Dhaka%2C%20Bangladesh-FF7A1C?style=for-the-badge" alt="Dhaka, Bangladesh">
</p>

# Isaac Digital Solution Lab (IDSL) — Official Brand Assets

Complete brand identity system, Light & Dark design tokens, corporate stationery, physical signage, social media kits, motion videos, pitch decks, and developer assets for **Isaac Digital Solution Lab (IDSL)** — *“let’s fix your issues together.”*

## Quick Links

- **Live Brand Portal (GitHub Pages):** https://sofiullah-iqbal-kiron.github.io/IDSL-Assets/
- **Interactive Brand Portal (Local / Repo):** [`final-assets/outputs/index.html`](./final-assets/outputs/index.html)
- **Master Brand Identity Book (8-Page PDF):** [`final-assets/outputs/brand-book/IDSL-Brand-Book.pdf`](./final-assets/outputs/brand-book/IDSL-Brand-Book.pdf)
- **Concise Usage Guidelines:** [`final-assets/outputs/brand-guidelines.md`](./final-assets/outputs/brand-guidelines.md)
- **Logo Showcase Board:** [`final-assets/outputs/presentation.html`](./final-assets/outputs/presentation.html)

---

## Core Brand Identity

| Element | Specification |
|---|---|
| **Mark Concept** | **Orbital Swirl + Slanted Spark-S** — two sweeping partner hooks embracing a kinetic *S* diamond (*“S” = Solution*) |
| **Deep Navy** | `#0E2148` (Primary anchor, wordmark, dark surfaces) |
| **Cyan-Sky** | `#18A4E0` (Partner arc & highlights; accessible text `#0369A1` light / `#38BDF8` dark) |
| **Warm Orange** | `#FF7A1C` (Slanted Spark-S & primary CTAs; accessible text `#C2410C` light / `#FF8F3F` dark) |
| **Cool Slate** | `#475569` (Supporting body copy & taglines on light) |
| **Dark Canvas** | `#081226` (Dark-mode page canvas, surface `#0E2148`, elevated `#152D5E`) |
| **Typography** | **Manrope** ([OFL bundled](./final-assets/fonts/manrope/OFL.txt)), **JetBrains Mono** (code), **Hind Siliguri** (Bangla pairing) |

> **Light vs. Dark Rule:** Use `*-color.*` on light backgrounds and `*-on-dark.*` (optically thinned white + cyan + orange) on `#0E2148` / dark surfaces. Never stretch, recolour, or retype the outlined logo masters.

---

## Repository Structure

```text
brand-assets/
├── final-assets/
│   ├── outputs/                     # Production-ready brand kit (open outputs/index.html)
│   │   ├── index.html               # Interactive Light/Dark Brand Portal
│   │   ├── brand-book/              # IDSL-Brand-Book.pdf + HTML source
│   │   ├── digital/                 # Outlined SVG & PNG logo masters (Light, Dark, Black, White, Mono-Navy, 16px small cut)
│   │   ├── web/                     # Favicons (.ico, .svg, 16/32/48), PWA icons, site.webmanifest, head-snippet.html
│   │   ├── design-system/           # tokens.json, tokens.css, Tailwind v3 & v4 themes, palette sheets, SVG patterns
│   │   ├── stationery/              # Business cards, Letterhead, Office Pad, BDT Invoice, Proposal Covers, ID Badges, DL Envelopes, Stamps
│   │   ├── signage/                 # Office Fascia Signboards, Reception Wall Plaques, Roll-Up Standees (Dark & Light)
│   │   ├── social/                  # Avatars, LinkedIn/FB/YouTube/X/GitHub banners, OG cards, post/story/thumbnail templates, Zoom/Meet BGs
│   │   ├── motion/                  # Upload-ready MP4 videos (16:9, 9:16, 1:1), looping GIF, CSS-animated SVG
│   │   └── comms-and-dev/           # 8-slide Pitch Decks (Dark & Light PDF), Email Signatures, Transactional Email, GitHub headers
│   ├── motion-projects/             # Editable HyperFrames HTML/GSAP source projects for all motion videos
│   ├── fonts/manrope/               # Manrope Variable TTF + SIL OFL license
│   ├── src/                         # Python generators for logo masters & full dual-mode brand kit
│   └── brief.md                     # Original brand design brief
├── old-references/                  # Legacy logo source archive
├── requirements.txt                 # Python dependencies to regenerate assets
└── README.md
```

---

## Developer Quick Start

### 1. Website Tokens & Theme Switching
Drop [`design-system/tokens.css`](./final-assets/outputs/design-system/tokens.css) into your app alongside the Tailwind v4 theme ([`tailwind.theme.css`](./final-assets/outputs/design-system/tailwind.theme.css)) or Tailwind v3 preset ([`tailwind.config.brand.js`](./final-assets/outputs/design-system/tailwind.config.brand.js)). Supports both OS `prefers-color-scheme: dark` and explicit `[data-theme="dark"]`.

### 2. Favicons & App Icons
Copy the contents of [`final-assets/outputs/web/`](./final-assets/outputs/web/) to your site root (`public/`) and paste [`head-snippet.html`](./final-assets/outputs/web/head-snippet.html) into `<head>`.

### 3. GitHub Adaptive README Banner
Copy the Light/Dark `<picture>` snippet from [`github-profile-readme-snippet.md`](./final-assets/outputs/comms-and-dev/github-profile-readme-snippet.md) into any IDSL repository `README.md`.

---

## Updating Contact Details & Regenerating

All stationery, signage, pitch decks, social templates, and the Brand Book pull from [`final-assets/src/brand_kit/brand-config.json`](./final-assets/src/brand_kit/brand-config.json).

1. Update domain, phone number, email, or team member details in `brand-config.json`.
2. Ensure Python 3 (`pip install -r requirements.txt`) and Chrome/Chromium (or `CHROME_BIN=/path/to/chrome`) are installed.
3. Rebuild public (GitHub-safe) deliverables:

```bash
python3 final-assets/src/brand_kit/build_brand_kit.py
```

4. *(Local-only billing files with TIN, bank, and MFS details):* Copy [`brand-config.private.example.json`](./final-assets/src/brand_kit/brand-config.private.example.json) to `final-assets/src/brand_kit/brand-config.private.json` (gitignored) and run:

```bash
python3 final-assets/src/brand_kit/build_brand_kit.py --private
```

Private invoices and letterheads are exported to `final-assets/private-outputs/stationery/` (strictly gitignored).

### Editing Motion Videos
Source compositions live in [`final-assets/motion-projects/`](./final-assets/motion-projects/) (`yt-intro`, `reels-shorts`, `social-square`, `linkedin-promo`, `symbol-loop`). Preview or re-render any project with [HyperFrames](https://hyperframes.studio/):

```bash
npx --yes hyperframes@0.9.61 render final-assets/motion-projects/yt-intro --quality delivery -o final-assets/outputs/motion/idsl-youtube-intro-16x9.mp4
```

---

## Legal & Trademark Note

Before filing trademark applications with **DPDT Bangladesh** (`dpdt.gov.bd`, Class 9 & Class 42), perform a formal Form TM-4 registry clearance search using the 1-colour black masters (`idsl-symbol-black.svg` and `idsl-horizontal-black.svg`).

- Brand marks & creative assets: © 2026 **Isaac Digital Solution Lab (IDSL)**.
- Typography: **Manrope** licensed under SIL Open Font License 1.1 ([`OFL.txt`](./final-assets/fonts/manrope/OFL.txt)).
