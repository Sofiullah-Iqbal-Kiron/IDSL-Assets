"""Master builder for the complete Isaac Digital Solution Lab (IDSL) Software Company Brand Kit.

Generates all dual-mode (Light + Dark) deliverables inside final-assets/outputs/:
  - design-system/  (W3C tokens.json, tokens.css, Tailwind v3/v4, palette sheets, SVG patterns)
  - stationery/     (Business cards, Letterhead, Office Pad, Invoice, Proposal Covers, ID Badges, DL Envelopes, Stamps)
  - signage/        (Office Signboards, Reception Plaques, Roll-Up Standee Banners)
  - social/         (YouTube, X, GitHub, OG, LinkedIn/FB light covers, Post/Carousel/Hiring/Story/Thumbnail templates, Meeting BGs)
  - comms-and-dev/  (8-slide Dark & Light Pitch Decks, Email Signatures, Transactional Email, GitHub adaptive README kit)
  - brand-book/     (IDSL-Brand-Book.pdf + HTML source)
  - index.html      (Interactive Light/Dark Brand Portal)

Usage:
  .venv/bin/python final-assets/src/brand_kit/build_brand_kit.py
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gen_design_system import build_design_system
from gen_stationery import build_stationery
from gen_signage import build_signage
from gen_social_kit import build_social_kit
from gen_comms_dev import build_comms_dev
from gen_brand_book_and_portal import build_brand_book_and_portal


def main() -> None:
    t0 = time.time()
    steps = [
        ("Design System (Light + Dark)", build_design_system),
        ("Corporate Stationery (Light + Dark)", build_stationery),
        ("Physical Signage (Light + Dark)", build_signage),
        ("Social & Meeting Kit (Light + Dark)", build_social_kit),
        ("Comms, Pitch Decks & GitHub Pack (Light + Dark)", build_comms_dev),
        ("Brand Book PDF & Interactive Portal", build_brand_book_and_portal),
    ]
    total = 0
    for name, fn in steps:
        st = time.time()
        files = fn()
        total += len(files)
        print(f"✓ {name}: {len(files)} files ({time.time() - st:.1f}s)")
    print(f"\nDone! Generated {total} brand-kit deliverables in {time.time() - t0:.1f}s.")


if __name__ == "__main__":
    main()
