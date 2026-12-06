# Isaac Digital Solution Lab (IDSL) — Logo Guidelines

> **Quick summary for non-designers:** Always use the provided files—never retype, recolour, or stretch the logo. Use `digital/*.svg` or `digital/*.png` for screens, `web/*` for websites and apps, and `social/*` for social profiles and banners.

---

## 1. The Logo & Idea
- **Idea:** Two sweeping orbital J-hooks (**Orbital Swirl**) embrace an active, forward-tilted **S-carved diamond spark** (*"S" = Solution*)—expressing two partners working side by side until the problem is solved (*"let's fix your issues together"*).
- **Versions & where to use them:**
  - **Horizontal (`idsl-horizontal-*`)** — Primary lockup for website headers, proposals, invoices, email signatures, and general headers.
  - **Horizontal + Tagline (`idsl-horizontal-tagline-*`)** — For hero banners, brochures, and welcome materials where space allows the tagline to read clearly.
  - **Stacked (`idsl-stacked-*` / `idsl-stacked-tagline-*`)** — For square layouts, office pads, signage, certificates, and event badges.
  - **Symbol only (`idsl-symbol-*`)** — For app icons, social avatars, favicons, and compact badges where `IDSL` already appears nearby.
  - **Small-size cut (`idsl-symbol-small.svg` / `favicon-16.png` / `favicon-32.png`)** — Simplified solid-diamond core built specifically for 16–24 px icons so it never blurs.
  - **Wordmark only (`idsl-wordmark-*`)** — When the symbol is already used separately on the same page.

---

## 2. Clear Space & Minimum Size
- **Clear space:** Keep a breathing zone of at least **1 × S-diamond height** (`~27 %` of the symbol height, or half the height of `IDSL` cap-height) around all four sides of any logo lockup. No text, borders, or other graphics may enter this zone.
- **Minimum sizes:**

| Version | Screen (minimum) | Print (minimum) | Notes |
|---|---|---|---|
| **Horizontal** | `140 px` wide | `35 mm` wide | Drop tagline below `220 px` / `55 mm` |
| **Horizontal + Tagline** | `220 px` wide | `55 mm` wide | Keeps tagline legible |
| **Stacked** | `110 px` wide | `28 mm` wide | — |
| **Stacked + Tagline** | `160 px` wide | `40 mm` wide | — |
| **Symbol** | `32 px` (`16 px` with small cut) | `8 mm` | Use `idsl-symbol-small.svg` at 16–24 px |

---

## 3. Colour Palette
All three brand colours maintain clean value separation in greyscale and one-colour print:

| Name | Role | HEX | RGB | CMYK (process) | Pantone (approx.) |
|---|---|---|---|---|---|
| **Deep Navy** | Primary anchor, wordmark, dark backgrounds | `#0E2148` | `14, 33, 72` | `96, 82, 34, 48` | `282 C` |
| **Cyan-Sky** | Active partner hook, highlights, on-dark accents | `#18A4E0` | `24, 164, 224` | `76, 17, 0, 0` | `2995 C` |
| **Warm Orange** | Central Slanted Spark-S (*Solution*), focal CTA | `#FF7A1C` | `255, 122, 28` | `0, 62, 92, 0` | `1505 C` |
| **Cool Slate** | Supporting tagline text on light surfaces | `#475569` | `71, 85, 105` | `66, 52, 37, 21` | `7545 C` |

*(Verify approximate Pantone swatches against a physical Pantone book before offset printing.)*

### Approved Logo / Background Pairs
- **On white / off-white (`#FFFFFF` / `#F7F7F4`):** Use `*-color.*` (Deep Navy + Cyan-Sky + Warm Orange).
- **On Deep Navy (`#0E2148`):** Use `*-on-dark.*` (White + Cyan-Sky + Warm Orange; uses the optically thinned reversed master).
- **One-colour print / stamps / embossing / invoices:** Use `*-black.*`, `*-white.*`, or `*-mono-navy.*`.
- **On photography:** Use `*-white.*` over a calm dark region, `*-black.*` over a calm bright region, or place `idsl-app-icon.*` / `avatar-navy-1024.png`.

---

## 4. Typography
- **Logo wordmark (`IDSL` / `Isaac Digital Solution Lab`):** Customized/outlined **Manrope** (ExtraBold `800` for `IDSL`, SemiBold `600` for `Isaac Digital Solution Lab`, Medium `500` for tagline). All vector masters have **outlined paths**—no font installation is required to open or print them.
- **Brand UI & document typography:** **Manrope** (SIL Open Font License — bundled in [OFL.txt](../fonts/manrope/OFL.txt)) for headings (`700`/`600`) and body (`400`/`500`).
- **Code / Developer UI pairing:** **JetBrains Mono** (`'JetBrains Mono', ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace`).
- **Bangla bilingual pairing:** **Hind Siliguri** or **Noto Sans Bengali** (`'Hind Siliguri', 'Noto Sans Bengali', 'Manrope', sans-serif`).
- **Web / Office fallback stack:** `'Manrope', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif`.

---

## 5. Don'ts
- Don't stretch, squash, or rotate the logo.
- Don't recolour parts outside the approved palette or add gradients, drop shadows, glows, or strokes.
- Don't rearrange, resize, or change the spacing between the symbol, `IDSL`, `Isaac Digital Solution Lab`, and tagline.
- Don't retype the wordmark in another font—always use the outlined SVG/PNG files.
- Don't place the `*-color` file on dark navy or busy photos (use `*-on-dark` or `*-white` instead).

---

## 6. Deliverables & Handover Notes
- **Folder map (`final-assets/outputs/`):**
  - `index.html` — Interactive Light/Dark Brand Portal linking every asset, token, PDF, video, and copyable HEX swatch.
  - `brand-book/` — `IDSL-Brand-Book.pdf` (8-page landscape brand identity manual) + `idsl-brand-book.html`.
  - `digital/` — SVG masters + transparent PNGs (`512`–`2400 px`) for symbol, horizontal, stacked, tagline, and wordmark variants across Light, Dark (`*-on-dark`), Black, White, and Mono-Navy.
  - `web/` — `favicon.ico` (16/32/48), `favicon.svg`, `idsl-favicon-small.svg`, `idsl-app-icon.svg` / `-1024.png`, PWA icons (`180`/`192`/`512`/maskable), `site.webmanifest`, and `head-snippet.html`.
  - `design-system/` — Dual-mode Light & Dark developer tokens (`tokens.json`, `tokens.css`, `tailwind.theme.css`, `tailwind.config.brand.js`), `palette-light.png` / `palette-dark.png` (WCAG contrast sheets), and seamless SVG brand patterns (`patterns/`).
  - `stationery/` — Business cards (Light & Dark `85×55 mm` PDF + preview PNGs), A4 Letterhead, Ruled Office Pad, Interactive BDT Invoice (HTML + ink-safe PDF), Client Proposal Covers (Light & Dark A4 PDF), Employee ID Badges (CR80 Light & Dark PDF), DL Envelopes (Light & Dark PDF), and Official Rubber Stamps (`navy`, `black`, `white` SVG + 1024 px PNG).
  - `signage/` — Office Fascia Signboards (`10:3`), Reception Wall Plaques (`2:1`), and Event Roll-Up Standees (`800×2000 mm`) in both Dark Navy and Light Acrylic editions (HTML + PDF + high-res PNG).
  - `social/` — Avatars (light/navy), LinkedIn & Facebook covers (dark/light), YouTube channel banners (`2560×1440`), X/Twitter headers (`1500×500`), GitHub org banners (`1280×640`), Website OG share cards (`1200×630`), Announcement / Case-Study / Hiring / Story / YouTube Thumbnail templates, and Zoom/Meet virtual backgrounds (`1920×1080`) — all in both Dark and Light modes.
  - `motion/` — Upload-ready social media motion assets + animated vector symbol:
    - `idsl-youtube-intro-16x9.mp4` (`1920×1080`, 30 fps, `6 s`) — YouTube intro/outro sting & widescreen bumpers.
    - `idsl-reels-shorts-9x16.mp4` (`1080×1920`, 30 fps, `8 s`) — Instagram Reels, YouTube Shorts, and Facebook Reels vertical opener.
    - `idsl-social-square-1x1.mp4` (`1080×1080`, 30 fps, `6 s`) — Instagram, Facebook, LinkedIn, and X/Twitter square feed light-to-dark brand flip.
    - `idsl-linkedin-twitter-promo-16x9.mp4` (`1920×1080`, 30 fps, `10 s`) — LinkedIn, X/Twitter, and Facebook silent-friendly 3-pillar company showcase.
    - `idsl-symbol-loop-1x1.mp4` (`1080×1080`, 30 fps, `4 s`) & `idsl-symbol-loop.gif` (`1080×1080`, 15 fps, infinite loop) — Seamless kinetic Orbital Swirl loop for avatars, posts, docs, and replies.
    - `idsl-symbol-motion.svg` — CSS-animated vector symbol for web (`prefers-reduced-motion` aware).
    - Editable HyperFrames source projects live in `final-assets/motion-projects/`.
  - `comms-and-dev/` — 8-slide Company Profile Pitch Decks (Dark & Light HTML + PDF), Light & Dark HTML Email Signatures, Dual-Mode Responsive Transactional Email Template, and GitHub Light/Dark adaptive README headers + Markdown snippet.
  - `presentation.html` — Interactive visual logo presentation board with mockups.
- **Updating contact info:** Edit `final-assets/src/brand_kit/brand-config.json` and run `.venv/bin/python final-assets/src/brand_kit/build_brand_kit.py` to rebuild all stationery, signage, social templates, decks, and brand book with real phone/domain/team details.
- **Trademark & registration note:** Before filing with **DPDT Bangladesh** (`dpdt.gov.bd`, Class 9 / Class 42), conduct a formal Form TM-4 registry search and reverse-image check with a Bangladeshi IP practitioner.
- **Print note:** All SVGs use RGB hex values for screen clarity; for offset printing or vinyl cutting, ask your printer to map the CMYK/Pantone values in Section 3 (every path in the SVG masters is already a closed filled outline—no live `<text>` or unexpanded strokes).
